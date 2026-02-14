# coding:utf-8
"""
示例 0: 使用配置文件

展示如何从 .env 文件加载配置，避免在代码中硬编码敏感信息。

配置文件位置: 项目根目录的 .env 文件

配置项说明:
- MINI_QMT_PATH: MiniQMT客户端路径
- ACCOUNT_ID: 交易账号
- ACCOUNT_TYPE: 账号类型 (STOCK/CREDIT/FUTURE)
- TEST_STOCKS: 测试股票列表
- KLINE_PERIODS: K线周期
- DATA_START_TIME: 数据起始时间

使用方法:
1. 复制 .env.example 为 .env
2. 修改 .env 中的配置项
3. 在代码中使用 load_dotenv() 加载配置
4. 使用 os.getenv() 读取配置值
"""

import os
from pathlib import Path
from dotenv import load_dotenv

# 加载 .env 文件
# 自动查找项目根目录的 .env 文件
env_path = Path(__file__).parent.parent / '.env'
load_dotenv(dotenv_path=env_path)

# 读取配置
MINI_QMT_PATH = os.getenv('MINI_QMT_PATH')
ACCOUNT_ID = os.getenv('ACCOUNT_ID')
ACCOUNT_TYPE = os.getenv('ACCOUNT_TYPE', 'STOCK')
TEST_STOCKS = os.getenv('TEST_STOCKS', '600000.SH,000001.SZ').split(',')
KLINE_PERIODS = os.getenv('KLINE_PERIODS', '1d,1m,5m').split(',')
DATA_START_TIME = os.getenv('DATA_START_TIME', '20240101')

# 打印配置信息（敏感信息部分隐藏）
print("=" * 60)
print("配置信息")
print("=" * 60)
print(f"MiniQMT路径: {MINI_QMT_PATH}")
print(f"账号ID: {ACCOUNT_ID[:4]}****{ACCOUNT_ID[-4:] if len(ACCOUNT_ID) > 8 else '****'}")
print(f"账号类型: {ACCOUNT_TYPE}")
print(f"测试股票: {TEST_STOCKS}")
print(f"K线周期: {KLINE_PERIODS}")
print(f"数据起始时间: {DATA_START_TIME}")
print("=" * 60)

# 验证配置
def validate_config():
    """验证配置是否完整"""
    errors = []
    
    if not MINI_QMT_PATH:
        errors.append("MINI_QMT_PATH 未配置")
    elif not Path(MINI_QMT_PATH).exists():
        errors.append(f"MiniQMT路径不存在: {MINI_QMT_PATH}")
    
    if not ACCOUNT_ID:
        errors.append("ACCOUNT_ID 未配置")
    
    if ACCOUNT_TYPE not in ['STOCK', 'CREDIT', 'FUTURE']:
        errors.append(f"ACCOUNT_TYPE 无效: {ACCOUNT_TYPE}，应为 STOCK/CREDIT/FUTURE")
    
    if errors:
        print("\n❌ 配置验证失败:")
        for error in errors:
            print(f"  - {error}")
        return False
    else:
        print("\n✅ 配置验证通过")
        return True

if __name__ == "__main__":
    validate_config()
    
    print("\n使用示例:")
    print("-" * 60)
    print("from dotenv import load_dotenv")
    print("import os")
    print("")
    print("# 加载配置")
    print("load_dotenv()")
    print("")
    print("# 读取配置")
    print("path = os.getenv('MINI_QMT_PATH')")
    print("account_id = os.getenv('ACCOUNT_ID')")
    print("account_type = os.getenv('ACCOUNT_TYPE', 'STOCK')")
    print("-" * 60)
