"""
测试FormatConverter的to_list()方法
"""

import pandas as pd
from format_converter import FormatConverter


def test_to_list_basic():
    """测试基本的to_list转换"""
    print("\n" + "="*80)
    print("测试to_list()方法 - 基本功能")
    print("="*80)
    
    # 创建测试数据
    df = pd.DataFrame({
        'stock_code': ['600000.SH', '000001.SZ'],
        'trade_date': ['2024-01-01', '2024-01-02'],
        'close': [10.5, 15.8],
        'volume': [1000000, 2000000]
    })
    
    print("\n原始DataFrame:")
    print(df)
    
    # 转换为list格式
    result = FormatConverter.to_list(df)
    
    print("\n转换后的list格式:")
    for row in result:
        print(row)
    
    # 验证结果
    assert isinstance(result, list), "返回值应该是list类型"
    assert len(result) == 3, "应该有3行（1行列名 + 2行数据）"
    assert result[0] == ['stock_code', 'trade_date', 'close', 'volume'], "第一行应该是列名"
    assert result[1] == ['600000.SH', '2024-01-01', 10.5, 1000000], "第二行应该是第一条数据"
    assert result[2] == ['000001.SZ', '2024-01-02', 15.8, 2000000], "第三行应该是第二条数据"
    
    print("\n✓ 基本功能测试通过")


def test_to_list_empty():
    """测试空DataFrame的to_list转换"""
    print("\n" + "="*80)
    print("测试to_list()方法 - 空DataFrame")
    print("="*80)
    
    # 创建空DataFrame
    df = pd.DataFrame(columns=['stock_code', 'trade_date', 'close', 'volume'])
    
    print("\n空DataFrame:")
    print(df)
    
    # 转换为list格式
    result = FormatConverter.to_list(df)
    
    print("\n转换后的list格式:")
    print(result)
    
    # 验证结果
    assert isinstance(result, list), "返回值应该是list类型"
    assert len(result) == 1, "空DataFrame应该只返回列名行"
    assert result[0] == ['stock_code', 'trade_date', 'close', 'volume'], "应该包含列名"
    
    print("\n✓ 空DataFrame测试通过")


def test_to_list_single_row():
    """测试单行DataFrame的to_list转换"""
    print("\n" + "="*80)
    print("测试to_list()方法 - 单行DataFrame")
    print("="*80)
    
    # 创建单行DataFrame
    df = pd.DataFrame({
        'stock_code': ['600000.SH'],
        'close': [10.5]
    })
    
    print("\n单行DataFrame:")
    print(df)
    
    # 转换为list格式
    result = FormatConverter.to_list(df)
    
    print("\n转换后的list格式:")
    for row in result:
        print(row)
    
    # 验证结果
    assert isinstance(result, list), "返回值应该是list类型"
    assert len(result) == 2, "应该有2行（1行列名 + 1行数据）"
    assert result[0] == ['stock_code', 'close'], "第一行应该是列名"
    assert result[1] == ['600000.SH', 10.5], "第二行应该是数据"
    
    print("\n✓ 单行DataFrame测试通过")


def test_to_list_via_convert():
    """测试通过convert()方法调用to_list"""
    print("\n" + "="*80)
    print("测试convert()方法 - list格式")
    print("="*80)
    
    # 创建测试数据
    df = pd.DataFrame({
        'name': ['Alice', 'Bob'],
        'age': [25, 30]
    })
    
    print("\n原始DataFrame:")
    print(df)
    
    # 通过convert方法转换
    result = FormatConverter.convert(df, 'list')
    
    print("\n转换后的list格式:")
    for row in result:
        print(row)
    
    # 验证结果
    assert isinstance(result, list), "返回值应该是list类型"
    assert len(result) == 3, "应该有3行"
    assert result[0] == ['name', 'age'], "第一行应该是列名"
    
    print("\n✓ convert()方法测试通过")


if __name__ == '__main__':
    try:
        test_to_list_basic()
        test_to_list_empty()
        test_to_list_single_row()
        test_to_list_via_convert()
        
        print("\n" + "="*80)
        print("所有测试通过！✓")
        print("="*80)
    except AssertionError as e:
        print(f"\n✗ 测试失败: {e}")
    except Exception as e:
        print(f"\n✗ 发生错误: {e}")
