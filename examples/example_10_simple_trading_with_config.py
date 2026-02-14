# coding:utf-8
"""
示例 10B: 简单买卖各一笔示例（使用配置文件）

展示基本的买卖操作流程，使用 .env 配置文件中的账号和路径信息。

⚠️ 交易风险警告 ⚠️
本示例涉及真实交易操作，使用前请注意:
1. 确保已充分理解代码逻辑
2. 建议先在模拟环境测试
3. 实盘操作需谨慎，交易有风险
4. 本示例仅供学习参考，不构成投资建议

配置说明:
- 所有配置从 .env 文件读取
- 无需在代码中硬编码敏感信息
- 修改配置只需编辑 .env 文件

原始文档: https://dict.thinktrader.net/nativeApi/code_examples.html
"""

import os
import time
import datetime
import sys
from pathlib import Path
from dotenv import load_dotenv
from xtquant import xtdata
from xtquant.xttrader import XtQuantTrader, XtQuantTraderCallback
from xtquant.xttype import StockAccount
from xtquant import xtconstant

# 加载配置
env_path = Path(__file__).parent.parent / '.env'
load_dotenv(dotenv_path=env_path)

# 从配置文件读取参数
MINI_QMT_PATH = os.getenv('MINI_QMT_PATH')
ACCOUNT_ID = os.getenv('ACCOUNT_ID')
ACCOUNT_TYPE = os.getenv('ACCOUNT_TYPE', 'STOCK')

# 验证配置
if not MINI_QMT_PATH or not ACCOUNT_ID:
    print("❌ 错误: 请先在 .env 文件中配置 MINI_QMT_PATH 和 ACCOUNT_ID")
    sys.exit(1)

print(f"✅ 使用配置:")
print(f"   路径: {MINI_QMT_PATH}")
print(f"   账号: {ACCOUNT_ID[:4]}****{ACCOUNT_ID[-4:] if len(ACCOUNT_ID) > 8 else '****'}")
print(f"   类型: {ACCOUNT_TYPE}")
print()

# 定义一个类 创建类的实例 作为状态的容器
class _a():
    pass

A = _a()
A.bought_list = []
A.hsa = xtdata.get_stock_list_in_sector('沪深A股')

def interact():
    """执行后进入repl模式"""
    import code
    code.InteractiveConsole(locals=globals()).interact()

xtdata.download_sector_data()

class MyXtQuantTraderCallback(XtQuantTraderCallback):
    def on_disconnected(self):
        """连接断开"""
        print(datetime.datetime.now(), '连接断开回调')
    
    def on_stock_order(self, order):
        """委托回报推送"""
        print(datetime.datetime.now(), '委托回调 投资备注', order.order_remark)
    
    def on_stock_trade(self, trade):
        """成交变动推送"""
        print(datetime.datetime.now(), '成交回调', trade.order_remark, 
              f"委托方向(48买 49卖) {trade.offset_flag} 成交价格 {trade.traded_price} 成交数量 {trade.traded_volume}")
    
    def on_order_error(self, order_error):
        """委托失败推送"""
        print(f"委托报错回调 {order_error.order_remark}{order_error.error_msg}")
    
    def on_cancel_error(self, cancel_error):
        """撤单失败推送"""
        print(datetime.datetime.now(), sys._getframe().f_code.co_name)
    
    def on_order_stock_async_response(self, response):
        """异步下单回报推送"""
        print(f"异步委托回调 投资备注: {response.order_remark}")
    
    def on_cancel_order_stock_async_response(self, response):
        """异步撤单回报"""
        print(datetime.datetime.now(), sys._getframe().f_code.co_name)
    
    def on_account_status(self, status):
        """账户状态回调"""
        print(datetime.datetime.now(), sys._getframe().f_code.co_name)

if __name__ == '__main__':
    print("start")
    
    # 使用配置文件中的路径
    path = MINI_QMT_PATH
    
    # 生成session id 整数类型 同时运行的策略不能重复
    session_id = int(time.time())
    xt_trader = XtQuantTrader(path, session_id)
    
    # 使用配置文件中的账号信息
    acc = StockAccount(ACCOUNT_ID, ACCOUNT_TYPE)
    
    # 创建交易回调类对象，并声明接收回调
    callback = MyXtQuantTraderCallback()
    xt_trader.register_callback(callback)
    
    # 启动交易线程
    xt_trader.start()
    
    # 建立交易连接，返回0表示连接成功
    connect_result = xt_trader.connect()
    print('建立交易连接，返回0表示连接成功', connect_result)
    
    if connect_result != 0:
        print("❌ 连接失败，请检查:")
        print("   1. MiniQMT客户端是否正在运行")
        print("   2. 路径配置是否正确")
        print("   3. session_id是否被占用")
        sys.exit(1)
    
    # 对交易回调进行订阅，订阅后可以收到交易主推，返回0表示订阅成功
    subscribe_result = xt_trader.subscribe(acc)
    print('对交易回调进行订阅，订阅后可以收到交易主推，返回0表示订阅成功', subscribe_result)
    
    # 取账号信息
    account_info = xt_trader.query_stock_asset(acc)
    # 取可用资金
    available_cash = account_info.m_dCash
    print(acc.account_id, '可用资金', available_cash)
    
    # 查账号持仓
    positions = xt_trader.query_stock_positions(acc)
    # 取各品种 总持仓 可用持仓
    position_total_dict = {i.stock_code : i.m_nVolume for i in positions}
    position_available_dict = {i.stock_code : i.m_nCanUseVolume for i in positions}
    print(acc.account_id, '持仓字典', position_total_dict)
    print(acc.account_id, '可用持仓字典', position_available_dict)
    
    # 买入 浦发银行 最新价 两万元
    stock = '600000.SH'
    target_amount = 20000
    full_tick = xtdata.get_full_tick([stock])
    print(f"{stock} 全推行情： {full_tick}")
    current_price = full_tick[stock]['lastPrice']
    
    # 买入金额 取目标金额 与 可用金额中较小的
    buy_amount = min(target_amount, available_cash)
    # 买入数量 取整为100的整数倍
    buy_vol = int(buy_amount / current_price / 100) * 100
    print(f"当前可用资金 {available_cash} 目标买入金额 {target_amount} 买入股数 {buy_vol}股")
    
    if buy_vol > 0:
        async_seq = xt_trader.order_stock_async(acc, stock, xtconstant.STOCK_BUY, buy_vol, 
                                                 xtconstant.FIX_PRICE, current_price,
                                                 'strategy_name', stock)
        print(f"✅ 已发送买入委托: {stock} {buy_vol}股")
    else:
        print(f"⚠️  资金不足，无法买入")
    
    # 卖出 500股
    stock = '513130.SH'
    # 目标数量
    target_vol = 500
    # 可用数量
    available_vol = position_available_dict[stock] if stock in position_available_dict else 0
    # 卖出量取目标量与可用量中较小的
    sell_vol = min(target_vol, available_vol)
    print(f"{stock} 目标卖出量 {target_vol} 可用数量 {available_vol} 卖出 {sell_vol}股")
    
    if sell_vol > 0:
        async_seq = xt_trader.order_stock_async(acc, stock, xtconstant.STOCK_SELL, sell_vol, 
                                                 xtconstant.LATEST_PRICE, -1,
                                                 'strategy_name', stock)
        print(f"✅ 已发送卖出委托: {stock} {sell_vol}股")
    else:
        print(f"⚠️  持仓不足，无法卖出")
    
    print(f"\n下单完成 等待回调")
    
    # 阻塞主线程退出
    xt_trader.run_forever()
    
    # 如果使用vscode pycharm等本地编辑器 可以进入交互模式 方便调试
    interact()
