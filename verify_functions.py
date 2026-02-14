"""
验证 FUNCTION_COMPATIBILITY_TABLE.md 中列出的函数是否真实可用
"""
import os
from dotenv import load_dotenv
from xtquant import xtdata
import time

# 加载配置
load_dotenv()

print("=" * 80)
print("XtQuant 函数可用性验证")
print("=" * 80)

# 测试用的股票代码
test_stock = "000001.SZ"
test_period = "1d"

results = {}

def test_function(category, func_name, test_code):
    """测试单个函数"""
    print(f"\n测试: {category} - {func_name}")
    try:
        result = test_code()
        if result is not None and result != {} and result != []:
            print(f"  ✅ 可用 - 返回数据: {type(result).__name__}")
            results[func_name] = "✅ 可用"
            return True
        else:
            print(f"  ⚠️ 可调用但返回空数据")
            results[func_name] = "⚠️ 返回空"
            return False
    except Exception as e:
        print(f"  ❌ 不可用 - 错误: {str(e)[:100]}")
        results[func_name] = f"❌ 错误: {str(e)[:50]}"
        return False

print("\n" + "=" * 80)
print("一、行情数据功能测试")
print("=" * 80)

# 1.1 历史数据下载 - 跳过测试（会阻塞）
print("\n【1.1 历史数据下载】")
print("  ⏭️ 跳过 - download_history_data (会阻塞)")
print("  ⏭️ 跳过 - download_financial_data (会阻塞)")
print("  ⏭️ 跳过 - download_sector_data (会阻塞)")
results["download_history_data"] = "⏭️ 跳过测试（会阻塞）"
results["download_financial_data"] = "⏭️ 跳过测试（会阻塞）"
results["download_sector_data"] = "⏭️ 跳过测试（会阻塞）"

# 1.2 行情数据查询
print("\n【1.2 行情数据查询】")
test_function(
    "行情数据查询", 
    "get_market_data",
    lambda: xtdata.get_market_data(['close'], [test_stock], period=test_period)
)

test_function(
    "行情数据查询", 
    "get_market_data_ex",
    lambda: xtdata.get_market_data_ex([], [test_stock], period=test_period, count=10)
)

test_function(
    "行情数据查询", 
    "get_full_tick",
    lambda: xtdata.get_full_tick([test_stock])
)

test_function(
    "行情数据查询", 
    "get_instrument_detail",
    lambda: xtdata.get_instrument_detail(test_stock)
)

test_function(
    "行情数据查询", 
    "get_instrument_type",
    lambda: xtdata.get_instrument_type(test_stock)
)

# 1.3 实时行情订阅
print("\n【1.3 实时行情订阅】")
print("  ⏭️ 跳过 - subscribe_quote (需要回调测试)")
results["subscribe_quote"] = "⏭️ 跳过测试（需要回调）"

# 1.4 除权除息数据
print("\n【1.4 除权除息数据】")
test_function(
    "除权除息数据", 
    "get_divid_factors",
    lambda: xtdata.get_divid_factors(test_stock)
)

# 测试期权（可能没有数据）
test_function(
    "除权除息数据", 
    "get_option_detail_data",
    lambda: xtdata.get_option_detail_data("sc2505C500.INE")
)

# 1.5 板块与成分股
print("\n【1.5 板块与成分股】")
test_function(
    "板块与成分股", 
    "get_sector_list",
    lambda: xtdata.get_sector_list()
)

test_function(
    "板块与成分股", 
    "get_stock_list_in_sector",
    lambda: xtdata.get_stock_list_in_sector("沪深A股")
)

test_function(
    "板块与成分股", 
    "get_index_weight",
    lambda: xtdata.get_index_weight("000300.SH")  # 沪深300
)

print("\n" + "=" * 80)
print("二、连接管理功能测试")
print("=" * 80)

# 2.1 基础连接
print("\n【2.1 基础连接】")
print(f"测试: 连接管理 - data_dir")
try:
    data_dir = xtdata.data_dir
    if data_dir:
        print(f"  ✅ 可用 - 数据目录: {data_dir}")
        results["data_dir"] = "✅ 可用"
    else:
        print(f"  ❌ 不可用 - 返回空")
        results["data_dir"] = "❌ 返回空"
except Exception as e:
    print(f"  ❌ 不可用 - 错误: {e}")
    results["data_dir"] = f"❌ 错误"

# 2.3 服务器状态
print("\n【2.3 服务器状态】")
test_function(
    "服务器状态", 
    "get_quote_server_status",
    lambda: xtdata.get_quote_server_status()
)

# 测试投研版功能（预期会失败）
print("\n【2.2 VIP连接（投研版专属）】")
print("测试: VIP连接 - watch_quote_server_status")
try:
    def dummy_callback(data):
        pass
    xtdata.watch_quote_server_status(dummy_callback)
    print(f"  ✅ 可用")
    results["watch_quote_server_status"] = "✅ 可用"
except Exception as e:
    if "未支持此功能" in str(e) or "function not realize" in str(e):
        print(f"  ❌ MiniQMT不支持（投研版功能）")
        results["watch_quote_server_status"] = "❌ 投研版专属"
    else:
        print(f"  ❌ 错误: {str(e)[:100]}")
        results["watch_quote_server_status"] = f"❌ 错误"

print("\n" + "=" * 80)
print("三、其他常用函数测试")
print("=" * 80)

# 测试更多函数
print("\n【其他查询函数】")

test_function(
    "其他查询", 
    "get_trading_dates",
    lambda: xtdata.get_trading_dates('SH', start_time='20240101', end_time='20240131')
)

test_function(
    "其他查询", 
    "get_stock_list_in_sector (指数)",
    lambda: xtdata.get_stock_list_in_sector("000300.SH")
)

test_function(
    "其他查询", 
    "get_l2_quote",
    lambda: xtdata.get_l2_quote([test_stock])
)

test_function(
    "其他查询", 
    "get_l2_order",
    lambda: xtdata.get_l2_order([test_stock])
)

test_function(
    "其他查询", 
    "get_l2_transaction",
    lambda: xtdata.get_l2_transaction([test_stock])
)

# 打印总结
print("\n" + "=" * 80)
print("测试总结")
print("=" * 80)

available = sum(1 for v in results.values() if "✅" in v)
empty_data = sum(1 for v in results.values() if "⚠️" in v)
unavailable = sum(1 for v in results.values() if "❌" in v)
total = len(results)

print(f"\n总计测试: {total} 个函数")
print(f"✅ 可用且有数据: {available} 个 ({available/total*100:.1f}%)")
print(f"⚠️ 可调用但返回空: {empty_data} 个 ({empty_data/total*100:.1f}%)")
print(f"❌ 不可用/错误: {unavailable} 个 ({unavailable/total*100:.1f}%)")

print("\n详细结果:")
for func_name, status in results.items():
    print(f"  {status} - {func_name}")

print("\n" + "=" * 80)
print("验证完成")
print("=" * 80)
