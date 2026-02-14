# coding: utf-8
"""
FormatConverter属性测试
使用hypothesis进行基于属性的测试
"""

import pytest
import pandas as pd
import json
from io import StringIO
from hypothesis import given, strategies as st, settings
from hypothesis.extra.pandas import data_frames, columns
from format_converter import FormatConverter


# 测试数据生成策略
@st.composite
def simple_dataframes(draw):
    """生成简单的测试DataFrame"""
    n_rows = draw(st.integers(min_value=1, max_value=20))
    n_cols = draw(st.integers(min_value=1, max_value=5))
    
    # 生成列名
    col_names = [f'col_{i}' for i in range(n_cols)]
    
    # 生成数据
    data = {}
    for col in col_names:
        data[col] = draw(st.lists(
            st.one_of(
                st.integers(min_value=-1000, max_value=1000),
                st.floats(min_value=-1000.0, max_value=1000.0, allow_nan=False, allow_infinity=False),
                st.text(alphabet=st.characters(blacklist_categories=('Cs',)), min_size=0, max_size=10)
            ),
            min_size=n_rows,
            max_size=n_rows
        ))
    
    return pd.DataFrame(data)


# Property 1: 格式类型验证
# 验证需求: RF.8
@given(
    df=simple_dataframes(),
    format_type=st.text().filter(lambda x: x not in ['dataframe', 'dict', 'list', 'json'])
)
@settings(max_examples=100)
def test_property_1_invalid_format_raises_error(df, format_type):
    """
    Property 1: 格式类型验证
    对于任何返回格式参数值，如果它不是['dataframe', 'dict', 'list', 'json']之一，
    系统应该抛出ValueError异常
    
    **Validates: Requirements RF.8**
    """
    with pytest.raises(ValueError, match="Unsupported format"):
        FormatConverter.convert(df, format_type)


@given(
    df=simple_dataframes(),
    format_type=st.sampled_from(['dataframe', 'dict', 'list', 'json'])
)
@settings(max_examples=100)
def test_property_1_valid_format_no_error(df, format_type):
    """
    Property 1: 格式类型验证（正向测试）
    对于任何有效的格式类型，不应该抛出ValueError
    
    **Validates: Requirements RF.8**
    """
    try:
        result = FormatConverter.convert(df, format_type)
        assert result is not None
    except ValueError:
        pytest.fail("Valid format should not raise ValueError")


if __name__ == "__main__":
    pytest.main([__file__, "-v"])


# Property 2: DataFrame格式返回类型
# 验证需求: RF.1
@given(df=simple_dataframes())
@settings(max_examples=100)
def test_property_2_dataframe_format_returns_dataframe(df):
    """
    Property 2: DataFrame格式返回类型
    对于任何有效数据和return_format='dataframe'，
    返回值应该是pandas.DataFrame类型的实例
    
    **Validates: Requirements RF.1**
    """
    result = FormatConverter.convert(df, 'dataframe')
    assert isinstance(result, pd.DataFrame), f"Expected DataFrame, got {type(result)}"


# Property 3: Dict格式返回类型和结构
# 验证需求: RF.2
@given(df=simple_dataframes())
@settings(max_examples=100)
def test_property_3_dict_format_returns_list_of_dicts(df):
    """
    Property 3: Dict格式返回类型和结构
    对于任何有效数据和return_format='dict'，
    返回值应该是list类型，且每个元素都是dict类型，
    且所有dict具有相同的键集合
    
    **Validates: Requirements RF.2**
    """
    result = FormatConverter.convert(df, 'dict')
    
    # 验证返回类型是list
    assert isinstance(result, list), f"Expected list, got {type(result)}"
    
    # 如果非空，验证每个元素都是dict
    if len(result) > 0:
        assert all(isinstance(item, dict) for item in result), \
            "All items should be dict"
        
        # 验证所有dict具有相同的键集合
        first_keys = set(result[0].keys())
        assert all(set(item.keys()) == first_keys for item in result), \
            "All dicts should have the same keys"


# Property 4: List格式返回类型和结构
# 验证需求: RF.3
@given(df=simple_dataframes())
@settings(max_examples=100)
def test_property_4_list_format_returns_list_with_header(df):
    """
    Property 4: List格式返回类型和结构
    对于任何有效数据和return_format='list'，
    返回值应该是list类型，第一个元素是列名列表，
    后续元素是数据行列表，且所有行长度相同
    
    **Validates: Requirements RF.3**
    """
    result = FormatConverter.convert(df, 'list')
    
    # 验证返回类型是list
    assert isinstance(result, list), f"Expected list, got {type(result)}"
    
    # 验证至少有一行（列名行）
    assert len(result) >= 1, "Should have at least header row"
    
    # 验证第一行是列名
    header = result[0]
    assert isinstance(header, list), "Header should be a list"
    assert len(header) == len(df.columns), "Header length should match DataFrame columns"
    
    # 验证所有数据行长度相同
    if len(result) > 1:
        expected_length = len(header)
        for i, row in enumerate(result[1:], start=1):
            assert isinstance(row, list), f"Row {i} should be a list"
            assert len(row) == expected_length, \
                f"Row {i} length {len(row)} should match header length {expected_length}"


# Property 5: JSON格式返回类型和有效性
# 验证需求: RF.4
@given(df=simple_dataframes())
@settings(max_examples=100)
def test_property_5_json_format_returns_valid_json_string(df):
    """
    Property 5: JSON格式返回类型和有效性
    对于任何有效数据和return_format='json'，
    返回值应该是str类型，且可以被json.loads()成功解析为list
    
    **Validates: Requirements RF.4**
    """
    result = FormatConverter.convert(df, 'json')
    
    # 验证返回类型是str
    assert isinstance(result, str), f"Expected str, got {type(result)}"
    
    # 验证可以被json.loads()解析
    try:
        parsed = json.loads(result)
    except json.JSONDecodeError as e:
        pytest.fail(f"JSON parsing failed: {e}")
    
    # 验证解析结果是list
    assert isinstance(parsed, list), f"Parsed JSON should be list, got {type(parsed)}"


# Property 6: 格式转换往返一致性
# 验证需求: RF.5, RF.6, RF.7
@given(
    df=simple_dataframes(),
    format_type=st.sampled_from(['dict', 'list', 'json'])
)
@settings(max_examples=100)
def test_property_6_format_roundtrip_consistency(df, format_type):
    """
    Property 6: 格式转换往返一致性
    对于任何非空DataFrame和任何有效格式类型（dict、list、json），
    将DataFrame转换为该格式再转换回DataFrame应该产生等价的数据
    （相同的行数、列数和值）
    
    **Validates: Requirements RF.5, RF.6, RF.7**
    """
    # 转换为目标格式
    converted = FormatConverter.convert(df, format_type)
    
    # 转换回DataFrame
    if format_type == 'dict':
        df_roundtrip = pd.DataFrame(converted)
    elif format_type == 'list':
        if len(converted) > 1:
            df_roundtrip = pd.DataFrame(converted[1:], columns=converted[0])
        else:
            df_roundtrip = pd.DataFrame(columns=converted[0])
    elif format_type == 'json':
        # 使用StringIO来避免pandas将字符串当作文件路径
        df_roundtrip = pd.read_json(StringIO(converted), orient='records')
    
    # 验证形状相同
    assert df.shape == df_roundtrip.shape, \
        f"Shape mismatch: original {df.shape}, roundtrip {df_roundtrip.shape}"
    
    # 验证列名相同
    assert list(df.columns) == list(df_roundtrip.columns), \
        f"Columns mismatch: original {list(df.columns)}, roundtrip {list(df_roundtrip.columns)}"
    
    # 验证数据值相同（考虑类型转换）
    # 注意：由于JSON序列化可能改变数据类型，我们需要更宽松的比较
    for col in df.columns:
        original_values = df[col].tolist()
        roundtrip_values = df_roundtrip[col].tolist()
        
        for i, (orig, rt) in enumerate(zip(original_values, roundtrip_values)):
            # 处理NaN值
            if pd.isna(orig) and pd.isna(rt):
                continue
            
            # 处理数值类型
            if isinstance(orig, (int, float)) and isinstance(rt, (int, float)):
                if pd.isna(orig) or pd.isna(rt):
                    assert pd.isna(orig) == pd.isna(rt), \
                        f"NaN mismatch at row {i}, col {col}"
                else:
                    # 使用近似相等比较，允许整数和浮点数之间的转换
                    # 例如：0 和 0.0 应该被认为是相等的
                    assert abs(float(orig) - float(rt)) < 1e-6, \
                        f"Value mismatch at row {i}, col {col}: {orig} != {rt}"
            else:
                # 字符串和其他类型直接比较
                assert str(orig) == str(rt), \
                    f"Value mismatch at row {i}, col {col}: {orig} != {rt}"
