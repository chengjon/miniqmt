# coding:utf-8
"""
示例 15: 指定session id范围连接交易

该示例演示指定session重试连接次数的代码处理。

说明:
- 100以内的id保留
- 在指定范围内随机尝试连接
- 所有id都尝试后仍失败则抛出异常

原始文档: https://dict.thinktrader.net/nativeApi/code_examples.html
"""

import os
from dotenv import load_dotenv

# 加载配置
load_dotenv()

def connect(path, session):
    """尝试连接交易接口"""
    from xtquant import xttrader
    trader = xttrader.XtQuantTrader(path, session)
    trader.start()
    connect_result = trader.connect()
    return trader if connect_result == 0 else None

def try_connect_range(path=None, max_attempts=10):
    """
    在session_id范围内尝试连接
    
    Args:
        path: MiniQMT路径，如果为None则从环境变量读取
        max_attempts: 最大尝试次数，默认10次
    """
    # 从配置文件读取路径
    if path is None:
        path = os.getenv('MINI_QMT_PATH')
    
    if not path:
        raise ValueError("未配置 MINI_QMT_PATH，请在 .env 文件中设置")
    
    print(f"MiniQMT路径: {path}")
    print(f"最大尝试次数: {max_attempts}")
    print("=" * 60)
    
    # 随机 session_id 的待尝试列表
    # 100以内的id保留
    ids = [i for i in range(100, 200)]
    import random
    random.shuffle(ids)
    
    # 只尝试指定次数
    ids = ids[:max_attempts]
    
    # 遍历id列表尝试连接
    for idx, session_id in enumerate(ids, 1):
        print(f'[{idx}/{max_attempts}] 尝试 session_id: {session_id}')
        trader = connect(path, session_id)
        if trader:
            print(f'✅ 连接成功! session_id: {session_id}')
            return trader
        else:
            print(f'❌ 连接失败，继续尝试下一个id')
            continue
    
    # 所有id都尝试后仍失败，放弃连接
    raise Exception(f'XtQuantTrader 连接失败，已尝试 {max_attempts} 次')

if __name__ == "__main__":
    try:
        trader = try_connect_range(max_attempts=10)
        
        print("=" * 60)
        print("连接成功，交易接口已就绪")
        print("按 Ctrl+C 停止程序")
        print("=" * 60)
        
        import time
        count = 0
        while True:
            print('.', end='', flush=True)
            time.sleep(2)
            count += 1
            if count % 30 == 0:
                print()  # 每60秒换行
                
    except KeyboardInterrupt:
        print("\n程序已停止")
    except Exception as e:
        print("\n" + "=" * 60)
        print("连接失败")
        print("=" * 60)
        print(f"错误信息: {e}")
        print("\n可能的原因:")
        print("  1. MiniQMT未运行")
        print("  2. 路径配置错误")
        print("  3. 所有session_id都已被占用")
        print("\n建议:")
        print("  1. 检查MiniQMT是否正在运行")
        print("  2. 检查 .env 文件中的 MINI_QMT_PATH 配置")
        print("  3. 关闭其他使用MiniQMT的程序")
        import traceback
        print("\n详细错误:")
        print(traceback.format_exc())
