# coding:utf-8
"""
示例 17: 下单后通过回调撤单

展示异步下单委托流程，包括下单、接收回调、撤单等完整流程。

异步下单委托流程:
1. order_stock_async发出委托
2. 回调on_order_stock_async_response收到回调信息
3. 回调on_stock_order收到委托信息
4. 回调cancel_order_stock_sysid_async发出异步撤单指令
5. 回调on_cancel_order_stock_async_response收到撤单回调信息
6. 回调on_stock_order收到委托信息

⚠️ 交易风险警告 ⚠️
本示例涉及真实交易操作，使用前请注意:
1. 确保已充分理解代码逻辑
2. 建议先在模拟环境测试
3. 实盘操作需谨慎，交易有风险
4. 本示例仅供学习参考，不构成投资建议

原始文档: https://dict.thinktrader.net/nativeApi/code_examples.html
"""

import pandas as pd
import numpy as np
import datetime
import os
from dotenv import load_dotenv
from xtquant import xtdata, xttrader
from xtquant.xttype import StockAccount
from xtquant import xtconstant
from xtquant.xttrader import XtQuantTraderCallback
import sys
import time

# 加载配置
load_dotenv()

strategy_name = "委托撤单测试"

class MyXtQuantTraderCallback(XtQuantTraderCallback):
    # 用于接收回调信息的类
    def on_stock_order(self, order):
        """
        委托回报推送
        :param order: XtOrder对象
        :return:
        """
        # 属性赋值
        account_type = order.account_type  # 账号类型
        account_id = order.account_id  # 资金账号
        stock_code = order.stock_code  # 证券代码，例如"600000.SH"
        order_id = order.order_id  # 订单编号
        order_sysid = order.order_sysid  # 柜台合同编号
        order_time = order.order_time  # 报单时间
        order_type = order.order_type  # 委托类型，参见数据字典
        order_volume = order.order_volume  # 委托数量
        price_type = order.price_type  # 报价类型，该字段在返回时为柜台返回类型，不等价于下单传入的price_type
        price = order.price  # 委托价格
        traded_volume = order.traded_volume  # 成交数量
        traded_price = order.traded_price  # 成交均价
        order_status = order.order_status  # 委托状态，参见数据字典
        status_msg = order.status_msg  # 委托状态描述，如废单原因
        strategy_name = order.strategy_name  # 策略名称
        order_remark = order.order_remark  # 委托备注
        direction = order.direction  # 多空方向，股票不适用；参见数据字典
        offset_flag = order.offset_flag  # 交易操作，用此字段区分股票买卖，期货开、平仓，期权买卖等
        
        # 打印输出
        print(f"""
        =============================
                委托信息
        =============================
        账号类型: {order.account_type}, 
        资金账号: {order.account_id},
        证券代码: {order.stock_code},
        订单编号: {order.order_id}, 
        柜台合同编号: {order.order_sysid},
        报单时间: {order.order_time},
        委托类型: {order.order_type},
        委托数量: {order.order_volume},
        报价类型: {order.price_type},
        委托价格: {order.price},
        成交数量: {order.traded_volume},
        成交均价: {order.traded_price},
        委托状态: {order.order_status},
        委托状态描述: {order.status_msg},
        策略名称: {order.strategy_name},
        委托备注: {order.order_remark},
        多空方向: {order.direction},
        交易操作: {order.offset_flag}
        """)
        
        if order.strategy_name == strategy_name:
            # 该委托是由本策略发出
            ssid = order.order_sysid
            status = order.order_status
            market = order.stock_code.split(".")[1]
            # print(ssid)
            if ssid and status in [50, 55]:
                # 使用cancel_order_stock_sysid_async时，投研端market参数可以填写为0，券商端按实际情况填写
                print(xt_trade.cancel_order_stock_sysid_async(account, 0, ssid))
    
    def on_stock_trade(self, trade):
        """
        成交变动推送
        :param trade: XtTrade对象
        :return:
        """
        print(datetime.datetime.now(), '成交回调', trade.order_remark, trade.stock_code, 
              trade.traded_volume, trade.offset_flag)
    
    def on_order_stock_async_response(self, response):
        """
        异步下单回报推送
        :param response: XtOrderResponse 对象
        :return:
        """
        print(datetime.datetime.now(), '异步下单编号为：', response.seq)
    
    def on_cancel_order_stock_async_response(self, response):
        """
        异步撤单回报
        :param response: XtCancelOrderResponse 对象
        :return:
        """
        account_type = response.account_type  # 账号类型
        account_id = response.account_id  # 资金账号
        order_id = response.order_id  # 订单编号
        order_sysid = response.order_sysid  # 柜台委托编号
        cancel_result = response.cancel_result  # 撤单结果
        seq = response.seq  # 异步撤单的请求序号
        
        print(f"""
            ===========================
                   异步撤单回调信息
            ===========================
            账号类型: {response.account_type}, 
            资金账号: {response.account_id},
            订单编号: {response.order_id}, 
            柜台委托编号: {response.order_sysid},
            撤单结果: {response.cancel_result},
            异步撤单的请求序号: {response.seq}""")
        pass

callback = MyXtQuantTraderCallback()

# 从配置文件读取账号信息
account_id = os.getenv('ACCOUNT_ID')
account_type = os.getenv('ACCOUNT_TYPE', 'STOCK')
mini_qmt_path = os.getenv('MINI_QMT_PATH')

if not account_id or not mini_qmt_path:
    print("错误: 未配置账号信息")
    print("请在 .env 文件中设置:")
    print("  MINI_QMT_PATH=你的MiniQMT路径")
    print("  ACCOUNT_ID=你的账号ID")
    print("  ACCOUNT_TYPE=STOCK 或 FUTURE")
    sys.exit(1)

print("=" * 60)
print("配置信息:")
print(f"  MiniQMT路径: {mini_qmt_path}")
print(f"  账号ID: {account_id}")
print(f"  账号类型: {account_type}")
print("=" * 60)

# 创建账号对象
if account_type == "FUTURE":
    account = StockAccount(account_id, account_type="FUTURE")
    # 使用当前有效的期货合约（2025年5月到期）
    code = "rb2505.SF"  # 螺纹钢期货
    print(f"使用期货合约: {code}")
else:
    account = StockAccount(account_id)
    # 使用股票代码
    code = "000001.SZ"  # 平安银行
    print(f"使用股票代码: {code}")

print("=" * 60)

# 创建交易对象
xt_trade = xttrader.XtQuantTrader(mini_qmt_path, int(time.time()))

# 注册接受回调
xt_trade.register_callback(callback) 

# 启动交易线程
xt_trade.start()

# 链接交易
connect_result = xt_trade.connect()

if connect_result != 0:
    print(f"❌ 连接失败，错误码: {connect_result}")
    print("\n可能的原因:")
    print("  1. MiniQMT未运行")
    print("  2. 路径配置错误")
    print("  3. session_id已被占用")
    sys.exit(1)

print("✅ 交易连接成功")

# 订阅账号信息，接受这个账号的回调，回调是账号维度的
subscribe_result = xt_trade.subscribe(account)
print(f"账号订阅结果: {subscribe_result}")
print("=" * 60)

# 获取行情数据
try:
    tick = xtdata.get_full_tick([code])[code]
    last_price = tick["lastPrice"]  # 最新价
    ask_price = round(tick["askPrice"][0], 3)  # 卖方1档价
    bid_price = round(tick["bidPrice"][4], 3)  # 买方5档价
    
    print(f"行情信息:")
    print(f"  最新价: {last_price}")
    print(f"  卖一价: {ask_price}")
    print(f"  买五价: {bid_price}")
except KeyError as e:
    print(f"❌ 无法获取 {code} 的行情数据")
    print(f"错误: {e}")
    print("\n可能的原因:")
    print("  1. 合约代码不存在或已过期")
    print("  2. 未订阅该合约的行情")
    print("  3. 行情数据未下载")
    print("\n建议:")
    if account_type == "FUTURE":
        print("  - 更新为当前有效的期货合约代码")
        print("  - 先运行: xtdata.subscribe_quote(code)")
    else:
        print("  - 检查股票代码是否正确")
        print("  - 先运行: xtdata.subscribe_quote(code)")
    sys.exit(1)

symbol_info = xtdata.get_instrument_detail(code)
up_limit = symbol_info["UpStopPrice"]
down_limit = symbol_info["DownStopPrice"]

print(f"  涨停价: {up_limit}")
print(f"  跌停价: {down_limit}")
print("=" * 60)

# 下单
if account_type == "FUTURE":
    lots = 1
    print(f"准备下单: 期货开多 {lots} 手，价格: {down_limit} (跌停价)")
    res_id = xt_trade.order_stock_async(account, code, xtconstant.FUTURE_OPEN_LONG, lots, 
                                         xtconstant.FIX_PRICE, down_limit, strategy_name, "跌停价/固定手数")
else:
    lots = 100
    print(f"准备下单: 股票买入 {lots} 股，价格: {bid_price} (买五价)")
    res_id = xt_trade.order_stock_async(account, code, xtconstant.STOCK_BUY, lots, 
                                         xtconstant.FIX_PRICE, bid_price, strategy_name, "买五价/固定手数")

print(f"下单请求已发送，请求ID: {res_id}")
print("=" * 60)
print("等待回调...")
print("按 Ctrl+C 停止程序")
print("=" * 60)

xtdata.run()
