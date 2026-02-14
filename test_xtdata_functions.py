"""
XtData 行情模块函数测试脚本

测试 XTDATA_FUNCTION_LIST.md 中列出的所有函数
"""
import os
import sys
from dotenv import load_dotenv
from xtquant import xtdata
import time
import traceback

# 加载配置
load_dotenv()

# 测试用的股票代码
TEST_STOCK = "000001.SZ"
TEST_STOCKS = ["000001.SZ", "600000.SH"]
TEST_PERIOD = "1d"
TEST_MARKET = "SZ"

# 测试结果存储
test_results = {}

def test_function(category, func_name, test_code, description=""):
    """测试单个函数"""
    print(f"\n{'='*80}")
    print(f"测试: {category} - {func_name}")
    if description:
        print(f"说明: {description}")
    print('='*80)
    
    try:
        result = test_code()
        
        # 判断结果
        if result is None:
            print(f"  ⚠️ 返回None")
            test_results[func_name] = {
                "status": "⚠️ 返回None",
                "category": category,
                "error": None
            }
            return False
        elif isinstance(result, (dict, list)) and len(result) == 0:
            print(f"  ⚠️ 返回空数据")
            test_results[func_name] = {
                "status": "⚠️ 返回空",
                "category": category,
                "error": None
            }
            return False
        else:
            result_type = type(result).__name__
            if isinstance(result, dict):
                print(f"  ✅ 可用 - 返回dict，包含 {len(result)} 个键")
            elif isinstance(result, list):
                print(f"  ✅ 可用 - 返回list，包含 {len(result)} 个元素")
            else:
                print(f"  ✅ 可用 - 返回类型: {result_type}")
            
            test_results[func_name] = {
                "status": "✅ 可用",
                "category": category,
                "error": None,
                "result_type": result_type
            }
            return True
            
    except Exception as e:
        error_msg = str(e)[:100]
        print(f"  ❌ 错误: {error_msg}")
        
        # 判断错误类型
        if "未支持此功能" in error_msg or "function not realize" in error_msg:
            status = "❌ 投研版专属"
        elif "invalid" in error_msg.lower():
            status = "❌ 参数错误"
        else:
            status = f"❌ 错误"
        
        test_results[func_name] = {
            "status": status,
            "category": category,
            "error": error_msg
        }
        return False

print("="*80)
print("XtData 行情模块函数测试")
print("="*80)
print(f"测试股票: {TEST_STOCK}")
print(f"测试周期: {TEST_PERIOD}")
print("="*80)

# ============================================================================
# 一、行情接口测试
# ============================================================================

print("\n" + "="*80)
print("一、行情接口测试")
print("="*80)

# 1.1 订阅相关 - 跳过测试（需要回调和阻塞）
print("\n【1.1 订阅相关】- 跳过测试（需要回调环境）")
for func in ["subscribe_quote", "subscribe_whole_quote", "unsubscribe_quote", 
             "run", "subscribe_formula", "unsubscribe_formula"]:
    test_results[func] = {
        "status": "⏭️ 跳过",
        "category": "订阅相关",
        "error": "需要回调环境或会阻塞"
    }

# 1.2 数据获取
print("\n【1.2 数据获取】")

test_function(
    "数据获取",
    "get_market_data",
    lambda: xtdata.get_market_data(['close'], [TEST_STOCK], period=TEST_PERIOD, count=10),
    "获取行情数据（主要接口）"
)

test_function(
    "数据获取",
    "get_market_data_ex",
    lambda: xtdata.get_market_data_ex([], [TEST_STOCK], period=TEST_PERIOD, count=10),
    "获取行情数据（扩展版本）"
)

test_function(
    "数据获取",
    "get_local_data",
    lambda: xtdata.get_local_data(['close'], [TEST_STOCK], period=TEST_PERIOD, count=10),
    "获取本地行情数据"
)

test_function(
    "数据获取",
    "get_full_tick",
    lambda: xtdata.get_full_tick([TEST_STOCK]),
    "获取全推数据"
)

test_function(
    "数据获取",
    "get_divid_factors",
    lambda: xtdata.get_divid_factors(TEST_STOCK),
    "获取除权数据"
)

test_function(
    "数据获取",
    "get_full_kline",
    lambda: xtdata.get_full_kline(['close'], [TEST_STOCK], period='1m', count=1),
    "获取最新交易日k线数据"
)

# 1.3 数据下载 - 跳过测试（会阻塞）
print("\n【1.3 数据下载】- 跳过测试（会阻塞）")
for func in ["download_history_data", "download_history_data2", 
             "download_history_contracts", "download_holiday_data",
             "download_cb_data", "download_etf_info"]:
    test_results[func] = {
        "status": "⏭️ 跳过",
        "category": "数据下载",
        "error": "会阻塞程序"
    }

# 1.4 模型相关 - 跳过测试（投研版专属）
print("\n【1.4 模型相关】- 跳过测试（投研版专属）")
for func in ["call_formula", "call_formula_batch", "generate_index_data"]:
    test_results[func] = {
        "status": "⏭️ 跳过",
        "category": "模型相关",
        "error": "投研版专属功能"
    }

# 1.5 其他查询
print("\n【1.5 其他查询】")

test_function(
    "其他查询",
    "get_holidays",
    lambda: xtdata.get_holidays(),
    "获取节假日数据"
)

test_function(
    "其他查询",
    "get_trading_calendar",
    lambda: xtdata.get_trading_calendar(TEST_MARKET, '20240101', '20240131'),
    "获取交易日历"
)

test_function(
    "其他查询",
    "get_cb_info",
    lambda: xtdata.get_cb_info(TEST_STOCK),
    "获取可转债基础信息"
)

test_function(
    "其他查询",
    "get_ipo_info",
    lambda: xtdata.get_ipo_info('20240101', '20240131'),
    "获取新股申购信息"
)

test_function(
    "其他查询",
    "get_period_list",
    lambda: xtdata.get_period_list(),
    "获取可用周期列表"
)

test_function(
    "其他查询",
    "get_etf_info",
    lambda: xtdata.get_etf_info(),
    "ETF申赎清单信息获取"
)

# ============================================================================
# 二、财务数据接口测试
# ============================================================================

print("\n" + "="*80)
print("二、财务数据接口测试")
print("="*80)

print("\n【2.1 财务数据】")

test_function(
    "财务数据",
    "get_financial_data",
    lambda: xtdata.get_financial_data([TEST_STOCK], ['Balance'], '20230101', '20231231'),
    "获取财务数据"
)

# 下载函数跳过
test_results["download_financial_data"] = {
    "status": "⏭️ 跳过",
    "category": "财务数据",
    "error": "会阻塞程序"
}
test_results["download_financial_data2"] = {
    "status": "⏭️ 跳过",
    "category": "财务数据",
    "error": "会阻塞程序"
}

# ============================================================================
# 三、基础行情信息测试
# ============================================================================

print("\n" + "="*80)
print("三、基础行情信息测试")
print("="*80)

print("\n【3.1 合约信息】")

test_function(
    "合约信息",
    "get_instrument_detail",
    lambda: xtdata.get_instrument_detail(TEST_STOCK),
    "获取合约基础信息"
)

test_function(
    "合约信息",
    "get_instrument_type",
    lambda: xtdata.get_instrument_type(TEST_STOCK),
    "获取合约类型"
)

test_function(
    "合约信息",
    "get_trading_dates",
    lambda: xtdata.get_trading_dates(TEST_MARKET, '20240101', '20240131'),
    "获取交易日列表"
)

print("\n【3.2 板块管理】")

test_function(
    "板块管理",
    "get_sector_list",
    lambda: xtdata.get_sector_list(),
    "获取板块列表"
)

test_function(
    "板块管理",
    "get_stock_list_in_sector",
    lambda: xtdata.get_stock_list_in_sector("沪深A股"),
    "获取板块成分股列表"
)

# 下载和管理函数跳过
test_results["download_sector_data"] = {
    "status": "⏭️ 跳过",
    "category": "板块管理",
    "error": "会阻塞程序"
}

for func in ["create_sector_folder", "create_sector", "add_sector",
             "remove_stock_from_sector", "remove_sector", "reset_sector"]:
    test_results[func] = {
        "status": "⏭️ 跳过",
        "category": "板块管理",
        "error": "管理类函数，不测试"
    }

print("\n【3.3 指数相关】")

test_function(
    "指数相关",
    "get_index_weight",
    lambda: xtdata.get_index_weight("000300.SH"),
    "获取指数成分权重信息"
)

test_results["download_index_weight"] = {
    "status": "⏭️ 跳过",
    "category": "指数相关",
    "error": "会阻塞程序"
}

# ============================================================================
# 四、Level-2 行情接口测试
# ============================================================================

print("\n" + "="*80)
print("四、Level-2 行情接口测试")
print("="*80)

print("\n【4.1 Level-2 数据获取】")

test_function(
    "Level-2数据",
    "get_l2_quote",
    lambda: xtdata.get_l2_quote([TEST_STOCK]),
    "获取Level-2实时行情快照"
)

test_function(
    "Level-2数据",
    "get_l2_order",
    lambda: xtdata.get_l2_order([TEST_STOCK]),
    "获取Level-2逐笔委托"
)

test_function(
    "Level-2数据",
    "get_l2_transaction",
    lambda: xtdata.get_l2_transaction([TEST_STOCK]),
    "获取Level-2逐笔成交"
)

# 这两个函数可能不存在，尝试测试
try:
    test_function(
        "Level-2数据",
        "get_l2_quote_aux",
        lambda: xtdata.get_l2_quote_aux([TEST_STOCK]),
        "获取Level-2实时行情补充"
    )
except AttributeError:
    test_results["get_l2_quote_aux"] = {
        "status": "❌ 函数不存在",
        "category": "Level-2数据",
        "error": "xtdata模块中不存在此函数"
    }

try:
    test_function(
        "Level-2数据",
        "get_l2_order_queue",
        lambda: xtdata.get_l2_order_queue([TEST_STOCK]),
        "获取Level-2委买委卖一档委托队列"
    )
except AttributeError:
    test_results["get_l2_order_queue"] = {
        "status": "❌ 函数不存在",
        "category": "Level-2数据",
        "error": "xtdata模块中不存在此函数"
    }

# ============================================================================
# 测试总结
# ============================================================================

print("\n" + "="*80)
print("测试总结")
print("="*80)

# 统计结果
status_count = {}
for func_name, result in test_results.items():
    status = result["status"].split()[0]  # 取状态标识
    status_count[status] = status_count.get(status, 0) + 1

total = len(test_results)
print(f"\n总计测试: {total} 个函数")
print(f"✅ 可用: {status_count.get('✅', 0)} 个")
print(f"⚠️ 返回空/None: {status_count.get('⚠️', 0)} 个")
print(f"❌ 错误/不支持: {status_count.get('❌', 0)} 个")
print(f"⏭️ 跳过测试: {status_count.get('⏭️', 0)} 个")

# 按分类统计
print("\n按分类统计:")
category_stats = {}
for func_name, result in test_results.items():
    category = result["category"]
    status = result["status"].split()[0]
    
    if category not in category_stats:
        category_stats[category] = {"✅": 0, "⚠️": 0, "❌": 0, "⏭️": 0}
    
    category_stats[category][status] = category_stats[category].get(status, 0) + 1

for category, stats in sorted(category_stats.items()):
    total_cat = sum(stats.values())
    available = stats.get("✅", 0)
    print(f"  {category}: {available}/{total_cat} 可用")

# 详细结果
print("\n详细结果:")
for func_name, result in sorted(test_results.items()):
    status = result["status"]
    print(f"  {status} - {func_name}")
    if result.get("error"):
        print(f"      原因: {result['error'][:80]}")

print("\n" + "="*80)
print("测试完成")
print("="*80)

# 保存结果到文件
import json
with open("test_results.json", "w", encoding="utf-8") as f:
    json.dump(test_results, f, ensure_ascii=False, indent=2)
print("\n测试结果已保存到: test_results.json")
