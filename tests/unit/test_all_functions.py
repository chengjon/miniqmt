# coding: utf-8
"""
XtQuant API 全功能测试文件
根据DOCS目录中的文档生成的测试用例
测试包括：xtdata行情模块和xttrader交易模块的主要功能
"""

import time
from datetime import datetime

# 导入配置
from config import MINI_QMT_PATH, ACCOUNT_ID, ACCOUNT_TYPE, TEST_STOCKS

# 会话ID
SESSION_ID = int(time.time())

# 测试用周期
TEST_PERIOD = '1d'

# ==================== 导入模块 ====================
try:
    from xtquant import xtdata
    from xtquant.xttrader import XtQuantTrader, XtQuantTraderCallback
    from xtquant.xttype import StockAccount
    from xtquant import xtconstant
    print("✓ 成功导入xtquant模块")
except ImportError as e:
    print(f"✗ 导入模块失败: {e}")
    print("请确保已安装xtquant库")
    exit(1)


# ==================== 测试结果记录 ====================
class TestResult:
    def __init__(self):
        self.passed = []
        self.failed = []
        self.skipped = []
    
    def add_pass(self, test_name):
        self.passed.append(test_name)
        print(f"✓ {test_name}")
    
    def add_fail(self, test_name, error):
        self.failed.append((test_name, str(error)))
        print(f"✗ {test_name}: {error}")
    
    def add_skip(self, test_name, reason):
        self.skipped.append((test_name, reason))
        print(f"⊘ {test_name}: {reason}")
    
    def summary(self):
        total = len(self.passed) + len(self.failed) + len(self.skipped)
        print("\n" + "="*60)
        print("测试总结")
        print("="*60)
        print(f"总计: {total} 个测试")
        print(f"通过: {len(self.passed)} 个")
        print(f"失败: {len(self.failed)} 个")
        print(f"跳过: {len(self.skipped)} 个")
        
        if self.failed:
            print("\n失败的测试:")
            for name, error in self.failed:
                print(f"  - {name}: {error}")


result = TestResult()


# ==================== XtData 行情模块测试 ====================
class TestXtData:
    """测试xtdata行情模块的所有主要功能"""
    
    @staticmethod
    def test_download_sector_data():
        """测试下载板块数据"""
        try:
            xtdata.download_sector_data()
            result.add_pass("download_sector_data - 下载板块数据")
        except Exception as e:
            result.add_fail("download_sector_data", e)
    
    @staticmethod
    def test_get_sector_list():
        """测试获取板块列表"""
        try:
            sectors = xtdata.get_sector_list()
            assert isinstance(sectors, list), "返回值应为列表"
            result.add_pass(f"get_sector_list - 获取板块列表 (共{len(sectors)}个板块)")
        except Exception as e:
            result.add_fail("get_sector_list", e)
    
    @staticmethod
    def test_get_stock_list_in_sector():
        """测试获取板块成分股"""
        try:
            stocks = xtdata.get_stock_list_in_sector('沪深A股')
            assert isinstance(stocks, list), "返回值应为列表"
            result.add_pass(f"get_stock_list_in_sector - 获取沪深A股 (共{len(stocks)}只)")
        except Exception as e:
            result.add_fail("get_stock_list_in_sector", e)
    
    @staticmethod
    def test_download_history_data():
        """测试下载历史行情数据"""
        try:
            for stock in TEST_STOCKS[:1]:  # 只测试一只股票
                xtdata.download_history_data(stock, period=TEST_PERIOD, start_time='20240101')
            result.add_pass("download_history_data - 下载历史行情")
        except Exception as e:
            result.add_fail("download_history_data", e)
    
    @staticmethod
    def test_get_market_data():
        """测试获取行情数据"""
        try:
            data = xtdata.get_market_data(
                field_list=['close', 'open', 'high', 'low'],
                stock_list=TEST_STOCKS,
                period=TEST_PERIOD,
                count=10
            )
            assert isinstance(data, dict), "返回值应为字典"
            result.add_pass(f"get_market_data - 获取行情数据 (字段数:{len(data)})")
        except Exception as e:
            result.add_fail("get_market_data", e)
    
    @staticmethod
    def test_get_market_data_ex():
        """测试获取行情数据扩展接口"""
        try:
            data = xtdata.get_market_data_ex(
                field_list=[],
                stock_list=TEST_STOCKS,
                period=TEST_PERIOD,
                count=10
            )
            assert isinstance(data, dict), "返回值应为字典"
            result.add_pass(f"get_market_data_ex - 获取行情数据扩展")
        except Exception as e:
            result.add_fail("get_market_data_ex", e)
    
    @staticmethod
    def test_get_full_tick():
        """测试获取全推数据"""
        try:
            tick_data = xtdata.get_full_tick(TEST_STOCKS)
            assert isinstance(tick_data, dict), "返回值应为字典"
            result.add_pass(f"get_full_tick - 获取全推数据 (股票数:{len(tick_data)})")
        except Exception as e:
            result.add_fail("get_full_tick", e)
    
    @staticmethod
    def test_get_instrument_detail():
        """测试获取合约基础信息"""
        try:
            detail = xtdata.get_instrument_detail(TEST_STOCKS[0])
            assert detail is not None, "返回值不应为空"
            result.add_pass("get_instrument_detail - 获取合约基础信息")
        except Exception as e:
            result.add_fail("get_instrument_detail", e)
    
    @staticmethod
    def test_get_instrument_type():
        """测试获取合约类型"""
        try:
            inst_type = xtdata.get_instrument_type(TEST_STOCKS[0])
            result.add_pass(f"get_instrument_type - 获取合约类型: {inst_type}")
        except Exception as e:
            result.add_fail("get_instrument_type", e)
    
    @staticmethod
    def test_get_trading_dates():
        """测试获取交易日列表"""
        try:
            dates = xtdata.get_trading_dates('SH', start_time='20240101', end_time='20241231')
            assert isinstance(dates, list), "返回值应为列表"
            result.add_pass(f"get_trading_dates - 获取交易日 (共{len(dates)}天)")
        except Exception as e:
            result.add_fail("get_trading_dates", e)
    
    @staticmethod
    def test_get_trading_calendar():
        """测试获取交易日历"""
        try:
            calendar = xtdata.get_trading_calendar('SH', start_time='20240101', end_time='20241231')
            result.add_pass("get_trading_calendar - 获取交易日历")
        except Exception as e:
            result.add_fail("get_trading_calendar", e)
    
    @staticmethod
    def test_download_financial_data():
        """测试下载财务数据"""
        try:
            xtdata.download_financial_data(TEST_STOCKS[:1])
            result.add_pass("download_financial_data - 下载财务数据")
        except Exception as e:
            result.add_fail("download_financial_data", e)
    
    @staticmethod
    def test_get_financial_data():
        """测试获取财务数据"""
        try:
            data = xtdata.get_financial_data(
                stock_list=TEST_STOCKS[:1],
                table_list=['Balance', 'Income'],
                start_time='20230101',
                end_time='20241231'
            )
            result.add_pass("get_financial_data - 获取财务数据")
        except Exception as e:
            result.add_fail("get_financial_data", e)
    
    @staticmethod
    def test_get_divid_factors():
        """测试获取除权数据"""
        try:
            divid = xtdata.get_divid_factors(TEST_STOCKS[0])
            result.add_pass("get_divid_factors - 获取除权数据")
        except Exception as e:
            result.add_fail("get_divid_factors", e)
    
    @staticmethod
    def test_subscribe_quote():
        """测试订阅行情"""
        try:
            def callback(data):
                pass
            
            seq = xtdata.subscribe_quote(
                TEST_STOCKS[0],
                period=TEST_PERIOD,
                count=0,
                callback=callback
            )
            assert seq > 0, "订阅应返回正数"
            
            # 取消订阅
            xtdata.unsubscribe_quote(seq)
            result.add_pass("subscribe_quote/unsubscribe_quote - 订阅/取消订阅行情")
        except Exception as e:
            result.add_fail("subscribe_quote", e)
    
    @staticmethod
    def test_get_period_list():
        """测试获取可用周期列表"""
        try:
            periods = xtdata.get_period_list()
            assert isinstance(periods, list), "返回值应为列表"
            result.add_pass(f"get_period_list - 获取周期列表 (共{len(periods)}个)")
        except Exception as e:
            result.add_fail("get_period_list", e)


# ==================== XtTrader 交易模块测试 ====================
class TestXtTrader:
    """测试xttrader交易模块的所有主要功能"""
    
    def __init__(self):
        self.xt_trader = None
        self.account = None
    
    def setup(self):
        """初始化交易连接"""
        try:
            # 创建回调类
            class MyCallback(XtQuantTraderCallback):
                def on_disconnected(self):
                    print("  [回调] 连接断开")
                
                def on_stock_order(self, order):
                    print(f"  [回调] 委托: {order.stock_code}")
                
                def on_stock_trade(self, trade):
                    print(f"  [回调] 成交: {trade.stock_code}")
                
                def on_order_error(self, order_error):
                    print(f"  [回调] 委托失败: {order_error.error_msg}")
                
                def on_cancel_error(self, cancel_error):
                    print(f"  [回调] 撤单失败: {cancel_error.error_msg}")
                
                def on_order_stock_async_response(self, response):
                    print(f"  [回调] 异步下单响应: {response.order_id}")
                
                def on_account_status(self, status):
                    print(f"  [回调] 账号状态: {status.status}")
            
            # 创建交易实例
            self.xt_trader = XtQuantTrader(MINI_QMT_PATH, SESSION_ID)
            self.account = StockAccount(ACCOUNT_ID, ACCOUNT_TYPE)
            
            # 注册回调
            callback = MyCallback()
            self.xt_trader.register_callback(callback)
            
            # 启动
            self.xt_trader.start()
            
            # 连接
            connect_result = self.xt_trader.connect()
            if connect_result != 0:
                raise Exception(f"连接失败，返回码: {connect_result}")
            
            # 订阅
            subscribe_result = self.xt_trader.subscribe(self.account)
            if subscribe_result != 0:
                raise Exception(f"订阅失败，返回码: {subscribe_result}")
            
            result.add_pass("XtTrader初始化 - 创建连接和订阅")
            return True
        except Exception as e:
            result.add_fail("XtTrader初始化", e)
            return False
    
    def test_query_stock_asset(self):
        """测试查询资产"""
        try:
            asset = self.xt_trader.query_stock_asset(self.account)
            if asset:
                result.add_pass(f"query_stock_asset - 查询资产 (可用资金:{asset.cash:.2f})")
            else:
                result.add_fail("query_stock_asset", "返回资产为空")
        except Exception as e:
            result.add_fail("query_stock_asset", e)
    
    def test_query_stock_positions(self):
        """测试查询持仓"""
        try:
            positions = self.xt_trader.query_stock_positions(self.account)
            result.add_pass(f"query_stock_positions - 查询持仓 (共{len(positions)}个)")
        except Exception as e:
            result.add_fail("query_stock_positions", e)
    
    def test_query_stock_orders(self):
        """测试查询委托"""
        try:
            orders = self.xt_trader.query_stock_orders(self.account)
            result.add_pass(f"query_stock_orders - 查询委托 (共{len(orders)}笔)")
        except Exception as e:
            result.add_fail("query_stock_orders", e)
    
    def test_query_stock_trades(self):
        """测试查询成交"""
        try:
            trades = self.xt_trader.query_stock_trades(self.account)
            result.add_pass(f"query_stock_trades - 查询成交 (共{len(trades)}笔)")
        except Exception as e:
            result.add_fail("query_stock_trades", e)
    
    def test_order_and_cancel(self):
        """测试下单和撤单（模拟，不实际成交）"""
        try:
            # 注意：这里使用一个不可能成交的价格进行测试
            test_stock = TEST_STOCKS[0]
            
            # 同步下单（使用极低价格，避免实际成交）
            order_id = self.xt_trader.order_stock(
                self.account,
                test_stock,
                xtconstant.STOCK_BUY,
                100,
                xtconstant.FIX_PRICE,
                0.01,  # 极低价格
                'test_strategy',
                'test_order'
            )
            
            if order_id > 0:
                result.add_pass(f"order_stock - 同步下单 (订单号:{order_id})")
                
                # 等待一下
                time.sleep(1)
                
                # 撤单
                cancel_result = self.xt_trader.cancel_order_stock(self.account, order_id)
                result.add_pass(f"cancel_order_stock - 撤单 (结果:{cancel_result})")
            else:
                result.add_fail("order_stock", f"下单失败，返回:{order_id}")
        except Exception as e:
            result.add_fail("order_stock/cancel_order_stock", e)
    
    def test_order_stock_async(self):
        """测试异步下单"""
        try:
            test_stock = TEST_STOCKS[0]
            
            # 异步下单
            seq = self.xt_trader.order_stock_async(
                self.account,
                test_stock,
                xtconstant.STOCK_BUY,
                100,
                xtconstant.FIX_PRICE,
                0.01,
                'test_strategy',
                'async_test'
            )
            
            if seq > 0:
                result.add_pass(f"order_stock_async - 异步下单 (序号:{seq})")
            else:
                result.add_fail("order_stock_async", f"异步下单失败，返回:{seq}")
        except Exception as e:
            result.add_fail("order_stock_async", e)
    
    def test_query_new_purchase_limit(self):
        """测试查询新股申购额度"""
        try:
            limit = self.xt_trader.query_new_purchase_limit(self.account)
            result.add_pass("query_new_purchase_limit - 查询新股申购额度")
        except Exception as e:
            result.add_fail("query_new_purchase_limit", e)
    
    def test_query_ipo_data(self):
        """测试查询新股信息"""
        try:
            ipo_data = self.xt_trader.query_ipo_data(self.account)
            result.add_pass(f"query_ipo_data - 查询新股信息 (共{len(ipo_data)}只)")
        except Exception as e:
            result.add_fail("query_ipo_data", e)
    
    def cleanup(self):
        """清理资源"""
        try:
            if self.xt_trader:
                self.xt_trader.stop()
            result.add_pass("XtTrader清理 - 停止交易连接")
        except Exception as e:
            result.add_fail("XtTrader清理", e)


# ==================== 主测试流程 ====================
def main():
    print("="*60)
    print("XtQuant API 全功能测试")
    print("="*60)
    print(f"开始时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print()
    
    # 测试XtData模块
    print("\n" + "="*60)
    print("测试 XtData 行情模块")
    print("="*60)
    
    xtdata_tests = [
        TestXtData.test_download_sector_data,
        TestXtData.test_get_sector_list,
        TestXtData.test_get_stock_list_in_sector,
        TestXtData.test_download_history_data,
        TestXtData.test_get_market_data,
        TestXtData.test_get_market_data_ex,
        TestXtData.test_get_full_tick,
        TestXtData.test_get_instrument_detail,
        TestXtData.test_get_instrument_type,
        TestXtData.test_get_trading_dates,
        TestXtData.test_get_trading_calendar,
        TestXtData.test_download_financial_data,
        TestXtData.test_get_financial_data,
        TestXtData.test_get_divid_factors,
        TestXtData.test_subscribe_quote,
        TestXtData.test_get_period_list,
    ]
    
    for test_func in xtdata_tests:
        try:
            test_func()
        except Exception as e:
            result.add_fail(test_func.__name__, f"测试执行异常: {e}")
        time.sleep(0.5)  # 避免请求过快
    
    # 测试XtTrader模块
    print("\n" + "="*60)
    print("测试 XtTrader 交易模块")
    print("="*60)
    print("注意: 交易模块测试需要正确配置账号信息")
    
    trader_test = TestXtTrader()
    
    # 初始化
    if trader_test.setup():
        time.sleep(2)  # 等待连接稳定
        
        # 执行查询测试
        trader_test.test_query_stock_asset()
        time.sleep(0.5)
        
        trader_test.test_query_stock_positions()
        time.sleep(0.5)
        
        trader_test.test_query_stock_orders()
        time.sleep(0.5)
        
        trader_test.test_query_stock_trades()
        time.sleep(0.5)
        
        trader_test.test_query_new_purchase_limit()
        time.sleep(0.5)
        
        trader_test.test_query_ipo_data()
        time.sleep(0.5)
        
        # 下单测试（谨慎）
        print("\n警告: 即将执行下单测试（使用极低价格，避免实际成交）")
        user_input = input("是否继续? (y/n): ")
        if user_input.lower() == 'y':
            trader_test.test_order_and_cancel()
            time.sleep(1)
            trader_test.test_order_stock_async()
        else:
            result.add_skip("order_stock/cancel_order_stock", "用户跳过")
            result.add_skip("order_stock_async", "用户跳过")
        
        # 清理
        trader_test.cleanup()
    else:
        result.add_skip("XtTrader所有测试", "初始化失败")
    
    # 输出测试总结
    result.summary()
    
    print(f"\n结束时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("="*60)


if __name__ == "__main__":
    main()
