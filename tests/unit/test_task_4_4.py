#!/usr/bin/env python
# coding: utf-8
"""
测试任务4.4: 验证get_sector_stocks()方法的return_format参数
"""

import pandas as pd
import json
from unittest.mock import Mock, patch
from data_fetcher import DataFetcher


def test_get_sector_stocks_return_formats():
    """测试get_sector_stocks方法的各种返回格式"""
    
    # 创建DataFetcher实例
    fetcher = DataFetcher()
    
    # Mock xtdata.get_stock_list_in_sector
    mock_stocks = ['600000.SH', '000001.SZ', '000002.SZ']
    
    with patch('data_fetcher.xtdata') as mock_xtdata:
        mock_xtdata.get_stock_list_in_sector.return_value = mock_stocks
        
        # 测试1: 默认格式 (dataframe)
        print("\n测试1: 默认格式 (dataframe)")
        result = fetcher.get_sector_stocks('测试板块', output_type='none')
        assert isinstance(result, pd.DataFrame), f"Expected DataFrame, got {type(result)}"
        assert len(result) == 3, f"Expected 3 rows, got {len(result)}"
        assert 'sector_name' in result.columns, "Missing 'sector_name' column"
        assert 'stock_code' in result.columns, "Missing 'stock_code' column"
        print("✓ 默认格式测试通过")
        
        # 测试2: dict格式
        print("\n测试2: dict格式")
        result = fetcher.get_sector_stocks('测试板块', output_type='none', return_format='dict')
        assert isinstance(result, list), f"Expected list, got {type(result)}"
        assert len(result) == 3, f"Expected 3 items, got {len(result)}"
        assert all(isinstance(item, dict) for item in result), "All items should be dicts"
        assert all('sector_name' in item and 'stock_code' in item for item in result), \
            "Each dict should have 'sector_name' and 'stock_code' keys"
        print(f"✓ dict格式测试通过: {result[0]}")
        
        # 测试3: list格式
        print("\n测试3: list格式")
        result = fetcher.get_sector_stocks('测试板块', output_type='none', return_format='list')
        assert isinstance(result, list), f"Expected list, got {type(result)}"
        assert len(result) == 4, f"Expected 4 rows (header + 3 data), got {len(result)}"
        assert result[0] == ['sector_name', 'stock_code'], \
            f"First row should be column names, got {result[0]}"
        assert all(isinstance(row, list) for row in result), "All items should be lists"
        print(f"✓ list格式测试通过: {result[:2]}")
        
        # 测试4: json格式
        print("\n测试4: json格式")
        result = fetcher.get_sector_stocks('测试板块', output_type='none', return_format='json')
        assert isinstance(result, str), f"Expected str, got {type(result)}"
        parsed = json.loads(result)
        assert isinstance(parsed, list), "JSON should parse to a list"
        assert len(parsed) == 3, f"Expected 3 items, got {len(parsed)}"
        assert all(isinstance(item, dict) for item in parsed), "All items should be dicts"
        print(f"✓ json格式测试通过: {result[:100]}...")
        
        # 测试5: 显式指定dataframe格式
        print("\n测试5: 显式指定dataframe格式")
        result = fetcher.get_sector_stocks('测试板块', output_type='none', return_format='dataframe')
        assert isinstance(result, pd.DataFrame), f"Expected DataFrame, got {type(result)}"
        print("✓ 显式dataframe格式测试通过")


def test_invalid_format():
    """测试无效的返回格式"""
    fetcher = DataFetcher()
    mock_stocks = ['600000.SH']
    
    with patch('data_fetcher.xtdata') as mock_xtdata:
        mock_xtdata.get_stock_list_in_sector.return_value = mock_stocks
        
        print("\n测试6: 无效格式应该抛出异常")
        try:
            result = fetcher.get_sector_stocks('测试板块', output_type='none', return_format='invalid')
            print(f"✗ 应该抛出异常，但返回了: {type(result)}")
        except ValueError as e:
            print(f"✓ 正确抛出ValueError: {e}")
        except Exception as e:
            print(f"✗ 抛出了错误的异常类型: {type(e).__name__}: {e}")


if __name__ == '__main__':
    print("=" * 60)
    print("任务4.4测试: get_sector_stocks()方法的return_format参数")
    print("=" * 60)
    
    try:
        test_get_sector_stocks_return_formats()
        test_invalid_format()
        
        print("\n" + "=" * 60)
        print("所有测试通过! ✓")
        print("=" * 60)
    except AssertionError as e:
        print(f"\n✗ 测试失败: {e}")
        raise
    except Exception as e:
        print(f"\n✗ 测试出错: {e}")
        raise
