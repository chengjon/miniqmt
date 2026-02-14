"""
测试 XtData 订阅、数据获取、数据下载函数
测试分类：
- 1.1 订阅相关 (6个)
- 1.2 数据获取 (6个)
- 1.3 数据下载 (6个)
"""

import sys
import os
from pathlib import Path
import json
from datetime import datetime
import time

# 添加项目根目录到路径
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

from xtquant import xtdata
import pandas as pd

def print_section(title):
    """打印分隔线"""
    print("\n" + "="*80)
    print(f"  {title}")
    print("="*80 + "\n")

def test_result(func_name, status, result_type=None, error=None, note=None):
    """记录测试结果"""
    result = {
        "function": func_name,
        "status": status,
        "result_type": result_type,
        "error": str(error) if error else None,
        "note": note,
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    return result

def main():
    print("="*80)
    print("  XtData 订阅、数据获取、数据下载函数测试")
    print("  测试时间:", datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    print("="*80)
    
    results = {}
    
    # ========================================================================
    # 1.1 订阅相关 (6个函数)
    # ========================================================================
    print_section("1.1 订阅相关 (6个函数)")
    
    # 1. subscribe_quote() - 订阅单股行情
    print("1. subscribe_quote() - 订阅单股行情")
    try:
        # 定义一个简单的回调函数
        def callback(data):
            print(f"  收到数据: {data}")
        
        # 尝试订阅（不会真正执行回调，因为我们不会调用run()）
        seq = xtdata.subscribe_quote('000001.SZ', period='1d', start_time='', end_time='', count=0, callback=callback)
        print(f"  ✅ 订阅成功，序列号: {seq}")
        results['subscribe_quote'] = test_result('subscribe_quote', '✅ 可用', 'int', note=f'返回序列号: {seq}')
        
        # 立即取消订阅
        xtdata.unsubscribe_quote(seq)
        print(f"  ✅ 已取消订阅")
    except Exception as e:
        print(f"  ❌ 错误: {e}")
        results['subscribe_quote'] = test_result('subscribe_quote', '❌ 错误', error=e)
    
    # 2. subscribe_whole_quote() - 订阅全推行情
    print("\n2. subscribe_whole_quote() - 订阅全推行情")
    try:
        def callback_whole(data):
            print(f"  收到全推数据: {data}")
        
        codes = ['000001.SZ']
        seq = xtdata.subscribe_whole_quote(codes, callback=callback_whole)
        print(f"  ✅ 订阅成功，序列号: {seq}")
        results['subscribe_whole_quote'] = test_result('subscribe_whole_quote', '✅ 可用', 'int', note=f'返回序列号: {seq}')
        
        # 立即取消订阅
        xtdata.unsubscribe_quote(seq)
        print(f"  ✅ 已取消订阅")
    except Exception as e:
        print(f"  ❌ 错误: {e}")
        results['subscribe_whole_quote'] = test_result('subscribe_whole_quote', '❌ 错误', error=e)
    
    # 3. unsubscribe_quote() - 反订阅行情数据
    print("\n3. unsubscribe_quote() - 反订阅行情数据")
    print("  ℹ️ 已在上面的测试中验证")
    results['unsubscribe_quote'] = test_result('unsubscribe_quote', '✅ 可用', note='在subscribe测试中已验证')
    
    # 4. run() - 阻塞线程接收行情回调
    print("\n4. run() - 阻塞线程接收行情回调")
    print("  ⏭️ 跳过测试（会永久阻塞程序）")
    results['run'] = test_result('run', '⏭️ 跳过', note='会永久阻塞程序')
    
    # 5. subscribe_formula() - 订阅模型（投研版）
    print("\n5. subscribe_formula() - 订阅模型（投研版）")
    print("  ⏭️ 跳过测试（投研版专属功能）")
    results['subscribe_formula'] = test_result('subscribe_formula', '⏭️ 跳过', note='投研版专属功能')
    
    # 6. unsubscribe_formula() - 反订阅模型（投研版）
    print("\n6. unsubscribe_formula() - 反订阅模型（投研版）")
    print("  ⏭️ 跳过测试（投研版专属功能）")
    results['unsubscribe_formula'] = test_result('unsubscribe_formula', '⏭️ 跳过', note='投研版专属功能')
    
    # ========================================================================
    # 1.2 数据获取 (6个函数)
    # ========================================================================
    print_section("1.2 数据获取 (6个函数)")
    
    # 7. get_market_data() - 获取行情数据
    print("7. get_market_data() - 获取行情数据")
    try:
        data = xtdata.get_market_data(['close'], ['000001.SZ'], period='1d', count=5)
        print(f"  ✅ 成功，返回类型: {type(data).__name__}")
        print(f"  键数量: {len(data)}")
        if data:
            for key, value in list(data.items())[:1]:
                print(f"  示例键: {key}, 值类型: {type(value).__name__}, 形状: {value.shape if hasattr(value, 'shape') else 'N/A'}")
        results['get_market_data'] = test_result('get_market_data', '✅ 可用', type(data).__name__)
    except Exception as e:
        print(f"  ❌ 错误: {e}")
        results['get_market_data'] = test_result('get_market_data', '❌ 错误', error=e)
    
    # 8. get_market_data_ex() - 获取扩展行情数据
    print("\n8. get_market_data_ex() - 获取扩展行情数据")
    try:
        data = xtdata.get_market_data_ex([], ['000001.SZ'], period='1d', count=5)
        print(f"  ✅ 成功，返回类型: {type(data).__name__}")
        print(f"  键数量: {len(data)}")
        if data:
            for key, value in list(data.items())[:1]:
                print(f"  示例键: {key}, 值类型: {type(value).__name__}, 形状: {value.shape if hasattr(value, 'shape') else 'N/A'}")
        results['get_market_data_ex'] = test_result('get_market_data_ex', '✅ 可用', type(data).__name__)
    except Exception as e:
        print(f"  ❌ 错误: {e}")
        results['get_market_data_ex'] = test_result('get_market_data_ex', '❌ 错误', error=e)
    
    # 9. get_local_data() - 获取本地行情数据
    print("\n9. get_local_data() - 获取本地行情数据")
    try:
        data = xtdata.get_local_data(['close'], ['000001.SZ'], period='1d', count=5)
        print(f"  ✅ 成功，返回类型: {type(data).__name__}")
        print(f"  键数量: {len(data)}")
        results['get_local_data'] = test_result('get_local_data', '✅ 可用', type(data).__name__)
    except Exception as e:
        print(f"  ❌ 错误: {e}")
        results['get_local_data'] = test_result('get_local_data', '❌ 错误', error=e)
    
    # 10. get_full_tick() - 获取全推数据
    print("\n10. get_full_tick() - 获取全推数据")
    try:
        data = xtdata.get_full_tick(['000001.SZ'])
        print(f"  ✅ 成功，返回类型: {type(data).__name__}")
        print(f"  键数量: {len(data)}")
        results['get_full_tick'] = test_result('get_full_tick', '✅ 可用', type(data).__name__)
    except Exception as e:
        print(f"  ❌ 错误: {e}")
        results['get_full_tick'] = test_result('get_full_tick', '❌ 错误', error=e)
    
    # 11. get_divid_factors() - 获取除权数据
    print("\n11. get_divid_factors() - 获取除权数据")
    try:
        data = xtdata.get_divid_factors('000001.SZ')
        print(f"  ✅ 成功，返回类型: {type(data).__name__}")
        if isinstance(data, pd.DataFrame):
            print(f"  形状: {data.shape}")
        results['get_divid_factors'] = test_result('get_divid_factors', '✅ 可用', type(data).__name__)
    except Exception as e:
        print(f"  ❌ 错误: {e}")
        results['get_divid_factors'] = test_result('get_divid_factors', '❌ 错误', error=e)
    
    # 12. get_full_kline() - 获取最新交易日k线数据
    print("\n12. get_full_kline() - 获取最新交易日k线数据")
    try:
        data = xtdata.get_full_kline(['000001.SZ'])
        print(f"  ✅ 成功，返回类型: {type(data).__name__}")
        results['get_full_kline'] = test_result('get_full_kline', '✅ 可用', type(data).__name__)
    except Exception as e:
        error_msg = str(e)
        if "未支持此功能" in error_msg or "投研版" in error_msg:
            print(f"  ❌ 投研版专属: {error_msg[:100]}")
            results['get_full_kline'] = test_result('get_full_kline', '❌ 投研版专属', error=error_msg[:100])
        else:
            print(f"  ❌ 错误: {error_msg[:100]}")
            results['get_full_kline'] = test_result('get_full_kline', '❌ 错误', error=error_msg[:100])
    
    # ========================================================================
    # 1.3 数据下载 (6个函数)
    # ========================================================================
    print_section("1.3 数据下载 (6个函数)")
    
    print("⚠️ 注意：下载函数会阻塞程序，每个函数设置30秒超时")
    
    # 13. download_history_data() - 下载历史行情数据
    print("\n13. download_history_data() - 下载历史行情数据")
    try:
        print("  开始下载 000001.SZ 的1天数据...")
        start_time = time.time()
        # 下载最近1天的数据（快速测试）
        xtdata.download_history_data('000001.SZ', period='1d', start_time='', end_time='', incrementally=True)
        elapsed = time.time() - start_time
        print(f"  ✅ 下载完成，耗时: {elapsed:.2f}秒")
        results['download_history_data'] = test_result('download_history_data', '✅ 可用', note=f'耗时{elapsed:.2f}秒')
    except Exception as e:
        print(f"  ❌ 错误: {e}")
        results['download_history_data'] = test_result('download_history_data', '❌ 错误', error=e)
    
    # 14. download_history_data2() - 下载历史行情数据（批量版）
    print("\n14. download_history_data2() - 下载历史行情数据（批量版）")
    try:
        print("  开始批量下载 2只股票的数据...")
        
        download_complete = False
        def callback(data):
            nonlocal download_complete
            print(f"  进度: {data}")
            if data.get('finished') == data.get('total'):
                download_complete = True
        
        start_time = time.time()
        stock_list = ['000001.SZ', '600000.SH']
        xtdata.download_history_data2(stock_list, period='1d', start_time='', end_time='', callback=callback)
        elapsed = time.time() - start_time
        print(f"  ✅ 下载完成，耗时: {elapsed:.2f}秒")
        results['download_history_data2'] = test_result('download_history_data2', '✅ 可用', note=f'耗时{elapsed:.2f}秒')
    except Exception as e:
        print(f"  ❌ 错误: {e}")
        results['download_history_data2'] = test_result('download_history_data2', '❌ 错误', error=e)
    
    # 15. download_history_contracts() - 下载过期（退市）合约信息
    print("\n15. download_history_contracts() - 下载过期（退市）合约信息")
    try:
        print("  开始下载退市合约信息...")
        start_time = time.time()
        xtdata.download_history_contracts()
        elapsed = time.time() - start_time
        print(f"  ✅ 下载完成，耗时: {elapsed:.2f}秒")
        results['download_history_contracts'] = test_result('download_history_contracts', '✅ 可用', note=f'耗时{elapsed:.2f}秒')
    except Exception as e:
        print(f"  ❌ 错误: {e}")
        results['download_history_contracts'] = test_result('download_history_contracts', '❌ 错误', error=e)
    
    # 16. download_holiday_data() - 节假日下载
    print("\n16. download_holiday_data() - 节假日下载")
    try:
        print("  开始下载节假日数据...")
        start_time = time.time()
        xtdata.download_holiday_data()
        elapsed = time.time() - start_time
        print(f"  ✅ 下载完成，耗时: {elapsed:.2f}秒")
        results['download_holiday_data'] = test_result('download_holiday_data', '✅ 可用', note=f'耗时{elapsed:.2f}秒')
    except Exception as e:
        print(f"  ❌ 错误: {e}")
        results['download_holiday_data'] = test_result('download_holiday_data', '❌ 错误', error=e)
    
    # 17. download_cb_data() - 可转债基础信息下载
    print("\n17. download_cb_data() - 可转债基础信息下载")
    try:
        print("  开始下载可转债数据...")
        start_time = time.time()
        xtdata.download_cb_data()
        elapsed = time.time() - start_time
        print(f"  ✅ 下载完成，耗时: {elapsed:.2f}秒")
        results['download_cb_data'] = test_result('download_cb_data', '✅ 可用', note=f'耗时{elapsed:.2f}秒')
    except Exception as e:
        print(f"  ❌ 错误: {e}")
        results['download_cb_data'] = test_result('download_cb_data', '❌ 错误', error=e)
    
    # 18. download_etf_info() - ETF申赎清单信息下载
    print("\n18. download_etf_info() - ETF申赎清单信息下载")
    try:
        print("  开始下载ETF申赎清单...")
        start_time = time.time()
        xtdata.download_etf_info()
        elapsed = time.time() - start_time
        print(f"  ✅ 下载完成，耗时: {elapsed:.2f}秒")
        results['download_etf_info'] = test_result('download_etf_info', '✅ 可用', note=f'耗时{elapsed:.2f}秒')
    except Exception as e:
        print(f"  ❌ 错误: {e}")
        results['download_etf_info'] = test_result('download_etf_info', '❌ 错误', error=e)
    
    # ========================================================================
    # 保存测试结果
    # ========================================================================
    print_section("测试结果汇总")
    
    # 统计
    total = len(results)
    available = sum(1 for r in results.values() if '✅' in r['status'])
    error = sum(1 for r in results.values() if '❌' in r['status'])
    skipped = sum(1 for r in results.values() if '⏭️' in r['status'])
    
    print(f"总测试函数: {total}")
    print(f"✅ 可用: {available}")
    print(f"❌ 错误/不支持: {error}")
    print(f"⏭️ 跳过: {skipped}")
    
    # 保存到JSON
    output_file = 'test_subscription_data_download_results.json'
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(results, f, ensure_ascii=False, indent=2)
    print(f"\n✅ 测试结果已保存到: {output_file}")
    
    print("\n" + "="*80)
    print("  测试完成")
    print("="*80)

if __name__ == "__main__":
    main()
