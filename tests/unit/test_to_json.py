"""
测试FormatConverter的to_json()方法
"""

import pandas as pd
import json
from format_converter import FormatConverter


def test_to_json_basic():
    """测试基本的to_json转换"""
    print("\n" + "="*80)
    print("测试to_json()方法 - 基本功能")
    print("="*80)
    
    # 创建测试数据
    df = pd.DataFrame({
        'stock_code': ['600000.SH', '000001.SZ'],
        'trade_date': pd.to_datetime(['2024-01-01', '2024-01-02']),
        'close': [10.5, 15.8],
        'volume': [1000000, 2000000]
    })
    
    print("\n原始DataFrame:")
    print(df)
    print(f"\nDataFrame类型: {type(df)}")
    print(f"trade_date列类型: {df['trade_date'].dtype}")
    
    # 转换为json格式
    result = FormatConverter.to_json(df)
    
    print("\n转换后的JSON字符串:")
    print(result)
    
    # 验证结果
    assert isinstance(result, str), "返回值应该是str类型"
    
    # 验证JSON可以被解析
    parsed = json.loads(result)
    assert isinstance(parsed, list), "解析后应该是list类型"
    assert len(parsed) == 2, "应该有2条记录"
    
    # 验证数据内容
    assert parsed[0]['stock_code'] == '600000.SH', "第一条记录的stock_code应该正确"
    assert parsed[0]['close'] == 10.5, "第一条记录的close应该正确"
    assert parsed[0]['volume'] == 1000000, "第一条记录的volume应该正确"
    
    # 验证日期格式（ISO格式）
    assert 'trade_date' in parsed[0], "应该包含trade_date字段"
    assert '2024-01-01' in parsed[0]['trade_date'], "日期应该包含2024-01-01"
    
    print("\n✓ 基本功能测试通过")


def test_to_json_empty():
    """测试空DataFrame的to_json转换"""
    print("\n" + "="*80)
    print("测试to_json()方法 - 空DataFrame")
    print("="*80)
    
    # 创建空DataFrame
    df = pd.DataFrame(columns=['stock_code', 'trade_date', 'close', 'volume'])
    
    print("\n空DataFrame:")
    print(df)
    
    # 转换为json格式
    result = FormatConverter.to_json(df)
    
    print("\n转换后的JSON字符串:")
    print(result)
    
    # 验证结果
    assert isinstance(result, str), "返回值应该是str类型"
    assert result == "[]", "空DataFrame应该返回空数组字符串"
    
    # 验证可以被解析
    parsed = json.loads(result)
    assert isinstance(parsed, list), "解析后应该是list类型"
    assert len(parsed) == 0, "应该是空列表"
    
    print("\n✓ 空DataFrame测试通过")


def test_to_json_single_row():
    """测试单行DataFrame的to_json转换"""
    print("\n" + "="*80)
    print("测试to_json()方法 - 单行DataFrame")
    print("="*80)
    
    # 创建单行DataFrame
    df = pd.DataFrame({
        'stock_code': ['600000.SH'],
        'close': [10.5]
    })
    
    print("\n单行DataFrame:")
    print(df)
    
    # 转换为json格式
    result = FormatConverter.to_json(df)
    
    print("\n转换后的JSON字符串:")
    print(result)
    
    # 验证结果
    assert isinstance(result, str), "返回值应该是str类型"
    
    parsed = json.loads(result)
    assert isinstance(parsed, list), "解析后应该是list类型"
    assert len(parsed) == 1, "应该有1条记录"
    assert parsed[0]['stock_code'] == '600000.SH', "stock_code应该正确"
    assert parsed[0]['close'] == 10.5, "close应该正确"
    
    print("\n✓ 单行DataFrame测试通过")


def test_to_json_via_convert():
    """测试通过convert()方法调用to_json"""
    print("\n" + "="*80)
    print("测试convert()方法 - json格式")
    print("="*80)
    
    # 创建测试数据
    df = pd.DataFrame({
        'name': ['Alice', 'Bob'],
        'age': [25, 30]
    })
    
    print("\n原始DataFrame:")
    print(df)
    
    # 通过convert方法转换
    result = FormatConverter.convert(df, 'json')
    
    print("\n转换后的JSON字符串:")
    print(result)
    
    # 验证结果
    assert isinstance(result, str), "返回值应该是str类型"
    
    parsed = json.loads(result)
    assert len(parsed) == 2, "应该有2条记录"
    assert parsed[0]['name'] == 'Alice', "第一条记录的name应该正确"
    assert parsed[1]['age'] == 30, "第二条记录的age应该正确"
    
    print("\n✓ convert()方法测试通过")


if __name__ == '__main__':
    try:
        test_to_json_basic()
        test_to_json_empty()
        test_to_json_single_row()
        test_to_json_via_convert()
        
        print("\n" + "="*80)
        print("所有测试通过！✓")
        print("="*80)
    except AssertionError as e:
        print(f"\n✗ 测试失败: {e}")
    except Exception as e:
        print(f"\n✗ 发生错误: {e}")
