"""
显示11个可用函数的实际数据
测试日期: 2026-02-14
Python版本: 3.13
"""

import sys
import os
from pathlib import Path

# 添加项目根目录到路径
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

from xtquant import xtdata
import pandas as pd
import json
from datetime import datetime

def print_section(title):
    """打印分隔线"""
    print("\n" + "="*80)
    print(f"  {title}")
    print("="*80 + "\n")

def print_data(data, max_items=10):
    """格式化打印数据"""
    if isinstance(data, dict):
        print(f"类型: dict, 键数量: {len(data)}")
        for i, (key, value) in enumerate(data.items()):
            if i >= max_items:
                print(f"... (还有 {len(data) - max_items} 个键)")
                break
            print(f"\n键: {key}")
            if isinstance(value, pd.DataFrame):
                print(f"  类型: DataFrame")
                print(f"  形状: {value.shape}")
                print(f"  列名: {list(value.columns)}")
                if not value.empty:
                    print(f"  前3行数据:")
                    print(value.head(3).to_string(index=True))
            elif isinstance(value, dict):
                print(f"  类型: dict, 键: {list(value.keys())[:10]}")
                if len(value) > 0:
                    first_key = list(value.keys())[0]
                    print(f"  示例 [{first_key}]: {value[first_key]}")
            elif isinstance(value, list):
                print(f"  类型: list, 长度: {len(value)}")
                print(f"  前5项: {value[:5]}")
            else:
                print(f"  类型: {type(value).__name__}")
                print(f"  值: {value}")
    elif isinstance(data, pd.DataFrame):
        print(f"类型: DataFrame")
        print(f"形状: {data.shape}")
        print(f"列名: {list(data.columns)}")
        if not data.empty:
            print(f"\n前5行数据:")
            print(data.head(5).to_string(index=True))
    elif isinstance(data, list):
        print(f"类型: list, 长度: {len(data)}")
        if len(data) > 0:
            print(f"前{min(20, len(data))}项:")
            for i, item in enumerate(data[:20]):
                print(f"  [{i}] {item}")
            if len(data) > 20:
                print(f"  ... (还有 {len(data) - 20} 项)")
    else:
        print(f"类型: {type(data).__name__}")
        print(f"值: {data}")

def main():
    print("="*80)
    print("  XtData 11个可用函数实际数据展示")
    print("  测试时间:", datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    print("="*80)
    
    # 设置MiniQMT路径（不需要显式连接，xtdata会自动连接）
    mini_qmt_path = os.getenv('MINI_QMT_PATH', r'D:\国金证券QMT交易端\userdata_mini')
    print(f"\nMiniQMT路径: {mini_qmt_path}")
    print("开始获取数据...")
    
    # 测试股票代码
    test_stock = '000001.SZ'  # 平安银行
    test_stocks = ['000001.SZ', '600000.SH']  # 平安银行、浦发银行
    
    # 1. get_market_data() - 获取行情数据
    print_section("1. get_market_data() - 获取行情数据")
    try:
        data = xtdata.get_market_data(
            field_list=['open', 'high', 'low', 'close', 'volume'],
            stock_list=[test_stock],
            period='1d',
            count=10
        )
        print(f"测试参数: field_list=['open','high','low','close','volume'], stock_list=['{test_stock}'], period='1d', count=10")
        print_data(data)
    except Exception as e:
        print(f"❌ 错误: {e}")
    
    # 2. get_market_data_ex() - 获取扩展行情数据
    print_section("2. get_market_data_ex() - 获取扩展行情数据")
    try:
        data = xtdata.get_market_data_ex(
            field_list=[],  # 空列表返回所有字段
            stock_list=[test_stock],
            period='1d',
            count=5
        )
        print(f"测试参数: field_list=[], stock_list=['{test_stock}'], period='1d', count=5")
        print_data(data, max_items=1)  # 只显示第一个股票的数据
    except Exception as e:
        print(f"❌ 错误: {e}")
    
    # 3. get_local_data() - 获取本地行情数据
    print_section("3. get_local_data() - 获取本地行情数据")
    try:
        data = xtdata.get_local_data(
            field_list=['close', 'volume'],
            stock_list=[test_stock],
            period='1d',
            count=10
        )
        print(f"测试参数: field_list=['close','volume'], stock_list=['{test_stock}'], period='1d', count=10")
        print_data(data)
    except Exception as e:
        print(f"❌ 错误: {e}")
    
    # 4. get_full_tick() - 获取全推数据
    print_section("4. get_full_tick() - 获取全推数据")
    try:
        data = xtdata.get_full_tick([test_stock])
        print(f"测试参数: stock_list=['{test_stock}']")
        print_data(data)
    except Exception as e:
        print(f"❌ 错误: {e}")
    
    # 5. get_divid_factors() - 获取除权数据
    print_section("5. get_divid_factors() - 获取除权数据")
    try:
        data = xtdata.get_divid_factors(test_stock)
        print(f"测试参数: stock_code='{test_stock}'")
        print_data(data)
    except Exception as e:
        print(f"❌ 错误: {e}")
    
    # 6. get_financial_data() - 获取财务数据
    print_section("6. get_financial_data() - 获取财务数据")
    try:
        data = xtdata.get_financial_data(
            stock_list=[test_stock],
            table_list=['Balance', 'Income'],
            start_time='20230101',
            end_time='20231231'
        )
        print(f"测试参数: stock_list=['{test_stock}'], table_list=['Balance','Income'], start='20230101', end='20231231'")
        print_data(data, max_items=2)
    except Exception as e:
        print(f"❌ 错误: {e}")
    
    # 7. get_instrument_detail() - 获取合约基础信息
    print_section("7. get_instrument_detail() - 获取合约基础信息")
    try:
        data = xtdata.get_instrument_detail(test_stock)
        print(f"测试参数: stock_code='{test_stock}'")
        print_data(data)
    except Exception as e:
        print(f"❌ 错误: {e}")
    
    # 8. get_instrument_type() - 获取合约类型
    print_section("8. get_instrument_type() - 获取合约类型")
    try:
        data = xtdata.get_instrument_type(test_stock)
        print(f"测试参数: stock_code='{test_stock}'")
        print_data(data)
    except Exception as e:
        print(f"❌ 错误: {e}")
    
    # 9. get_trading_dates() - 获取交易日列表
    print_section("9. get_trading_dates() - 获取交易日列表")
    try:
        data = xtdata.get_trading_dates('SZ', '20240101', '20240131')
        print(f"测试参数: market='SZ', start_time='20240101', end_time='20240131'")
        print_data(data)
    except Exception as e:
        print(f"❌ 错误: {e}")
    
    # 10. get_sector_list() - 获取板块列表
    print_section("10. get_sector_list() - 获取板块列表")
    try:
        data = xtdata.get_sector_list()
        print(f"测试参数: 无参数")
        print_data(data)
    except Exception as e:
        print(f"❌ 错误: {e}")
    
    # 11. get_stock_list_in_sector() - 获取板块成分股列表
    print_section("11. get_stock_list_in_sector() - 获取板块成分股列表")
    try:
        data = xtdata.get_stock_list_in_sector("沪深A股")
        print(f"测试参数: sector_name='沪深A股'")
        print(f"类型: list, 长度: {len(data)}")
        print(f"前20个股票:")
        for i, stock in enumerate(data[:20]):
            print(f"  [{i}] {stock}")
        if len(data) > 20:
            print(f"  ... (还有 {len(data) - 20} 个股票)")
    except Exception as e:
        print(f"❌ 错误: {e}")
    
    print("\n" + "="*80)
    print("  测试完成")
    print("="*80)

if __name__ == "__main__":
    main()
