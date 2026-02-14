# XtQuant数据集成系统 - 设计文档

## 概述

本设计文档描述了XtQuant数据集成系统中添加多种返回格式支持的实现方案。系统当前返回pandas DataFrame对象，新设计将添加`return_format`参数，支持多种输出格式（DataFrame、dict、list、json），同时保持向后兼容性。

### 设计目标

1. 为所有数据获取函数添加`return_format`参数
2. 支持4种返回格式：'dataframe'（默认）、'dict'、'list'、'json'
3. 保持向后兼容性 - 默认行为不变
4. 提供统一的格式转换逻辑
5. 确保数据完整性和类型安全

### 设计原则

- 最小侵入性：不破坏现有API
- 单一职责：格式转换逻辑集中管理
- 可扩展性：易于添加新格式
- 性能优先：避免不必要的转换

## 架构

### 系统架构图

```mermaid
graph TB
    A[用户调用] --> B[DataFetcher]
    B --> C[XtQuant API]
    C --> D[原始数据]
    D --> E[DataFrame转换]
    E --> F{return_format?}
    F -->|dataframe| G[返回DataFrame]
    F -->|dict| H[FormatConverter.to_dict]
    F -->|list| I[FormatConverter.to_list]
    F -->|json| J[FormatConverter.to_json]
    H --> K[返回dict]
    I --> L[返回list]
    J --> M[返回json]
```

### 模块结构

系统包含以下核心模块：

1. **data_fetcher.py** - 数据获取模块
   - 添加`return_format`参数到所有公共方法
   - 调用FormatConverter进行格式转换

2. **format_converter.py** - 格式转换模块（新增）
   - 提供统一的格式转换接口
   - 实现DataFrame到各种格式的转换逻辑

3. **data_output.py** - 数据输出模块
   - 更新以支持多种输入格式
   - 内部统一转换为DataFrame处理

4. **example_usage.py** - 使用示例
   - 添加新格式使用示例
   - 演示各种格式的应用场景

## 组件和接口

### FormatConverter类（新增）

格式转换器负责将DataFrame转换为其他格式。

```python
class FormatConverter:
    """数据格式转换器"""
    
    @staticmethod
    def convert(df: pd.DataFrame, format_type: str) -> Union[pd.DataFrame, dict, list, str]:
        """
        转换DataFrame到指定格式
        
        Args:
            df: 源DataFrame
            format_type: 目标格式 ('dataframe', 'dict', 'list', 'json')
            
        Returns:
            转换后的数据
            
        Raises:
            ValueError: 不支持的格式类型
        """
        pass
    
    @staticmethod
    def to_dict(df: pd.DataFrame) -> list:
        """
        转换为字典列表
        
        Args:
            df: 源DataFrame
            
        Returns:
            list of dict，每行一个字典
        """
        pass
    
    @staticmethod
    def to_list(df: pd.DataFrame) -> list:
        """
        转换为二维列表
        
        Args:
            df: 源DataFrame
            
        Returns:
            list of list，第一行为列名，后续为数据行
        """
        pass
    
    @staticmethod
    def to_json(df: pd.DataFrame) -> str:
        """
        转换为JSON字符串
        
        Args:
            df: 源DataFrame
            
        Returns:
            JSON字符串，records格式
        """
        pass
    
    @staticmethod
    def validate_format(format_type: str) -> bool:
        """
        验证格式类型是否有效
        
        Args:
            format_type: 格式类型字符串
            
        Returns:
            是否有效
        """
        pass
```

### DataFetcher类更新

所有数据获取方法添加`return_format`参数。

```python
class DataFetcher:
    """数据获取类"""
    
    def get_market_data(
        self,
        stock_list,
        period='1d',
        start_time='',
        end_time='',
        count=-1,
        field_list=None,
        output_type='print',
        filename=None,
        table_name=None,
        return_format='dataframe'  # 新增参数
    ):
        """
        获取行情数据
        
        Args:
            ... (现有参数)
            return_format: 返回格式
                - 'dataframe': pandas DataFrame（默认）
                - 'dict': 字典列表 [{col1: val1, col2: val2}, ...]
                - 'list': 二维列表 [[col1, col2, ...], [val1, val2, ...], ...]
                - 'json': JSON字符串
                
        Returns:
            根据return_format返回相应格式的数据
        """
        pass
    
    def get_financial_data(
        self,
        stock_list,
        table_list=None,
        start_time='',
        end_time='',
        output_type='print',
        filename=None,
        table_name=None,
        return_format='dataframe'  # 新增参数
    ):
        """获取财务数据"""
        pass
    
    def get_sector_stocks(
        self,
        sector_name,
        output_type='print',
        filename=None,
        table_name=None,
        return_format='dataframe'  # 新增参数
    ):
        """获取板块成分股"""
        pass
    
    def get_trading_dates(
        self,
        exchange='SH',
        start_time='',
        end_time='',
        output_type='print',
        filename=None,
        table_name=None,
        return_format='dataframe'  # 新增参数
    ):
        """获取交易日历"""
        pass
    
    def get_instrument_detail(
        self,
        stock_code,
        output_type='print',
        filename=None,
        table_name=None,
        return_format='dataframe'  # 新增参数
    ):
        """获取合约详细信息"""
        pass
```

### DataOutput类更新

更新以接受多种输入格式。

```python
class DataOutput:
    """数据输出类"""
    
    def output(
        self,
        data,  # 现在可以接受DataFrame、dict、list或json
        output_type='print',
        filename=None,
        table_name=None,
        title=None,
        max_rows=None
    ):
        """
        输出数据
        
        Args:
            data: 要输出的数据（DataFrame、dict、list或json字符串）
            ... (其他参数不变)
        """
        pass
    
    def _to_dataframe(self, data):
        """
        将各种格式转换为DataFrame
        
        Args:
            data: 输入数据（DataFrame、dict、list或json）
            
        Returns:
            pd.DataFrame
        """
        pass
```

## 数据模型

### 格式规范

#### DataFrame格式（默认）
```python
# pandas DataFrame对象
# 包含索引、列名和数据
df = pd.DataFrame({
    'stock_code': ['600000.SH', '000001.SZ'],
    'trade_date': ['2024-01-01', '2024-01-01'],
    'close': [10.5, 15.8],
    'volume': [1000000, 2000000]
})
```

#### Dict格式
```python
# 字典列表，每行一个字典
[
    {
        'stock_code': '600000.SH',
        'trade_date': '2024-01-01',
        'close': 10.5,
        'volume': 1000000
    },
    {
        'stock_code': '000001.SZ',
        'trade_date': '2024-01-01',
        'close': 15.8,
        'volume': 2000000
    }
]
```

#### List格式
```python
# 二维列表，第一行为列名
[
    ['stock_code', 'trade_date', 'close', 'volume'],
    ['600000.SH', '2024-01-01', 10.5, 1000000],
    ['000001.SZ', '2024-01-01', 15.8, 2000000]
]
```

#### JSON格式
```python
# JSON字符串，records格式
'[{"stock_code":"600000.SH","trade_date":"2024-01-01","close":10.5,"volume":1000000},{"stock_code":"000001.SZ","trade_date":"2024-01-01","close":15.8,"volume":2000000}]'
```

### 数据流

```mermaid
sequenceDiagram
    participant User
    participant DataFetcher
    participant XtQuant
    participant FormatConverter
    
    User->>DataFetcher: get_market_data(return_format='dict')
    DataFetcher->>XtQuant: 调用API
    XtQuant-->>DataFetcher: 返回原始数据
    DataFetcher->>DataFetcher: _convert_market_data()
    DataFetcher->>DataFetcher: 生成DataFrame
    DataFetcher->>FormatConverter: convert(df, 'dict')
    FormatConverter->>FormatConverter: to_dict(df)
    FormatConverter-->>DataFetcher: 返回dict
    DataFetcher-->>User: 返回dict数据
```


## 正确性属性

*属性是一个特征或行为，应该在系统的所有有效执行中保持为真——本质上是关于系统应该做什么的正式陈述。属性作为人类可读规范和机器可验证正确性保证之间的桥梁。*

### 格式转换属性

**Property 1: 格式类型验证**
*对于任何*返回格式参数值，如果它不是['dataframe', 'dict', 'list', 'json']之一，系统应该抛出ValueError异常
**验证需求: RF.8**

**Property 2: DataFrame格式返回类型**
*对于任何*有效数据和return_format='dataframe'，返回值应该是pandas.DataFrame类型的实例
**验证需求: RF.1**

**Property 3: Dict格式返回类型和结构**
*对于任何*有效数据和return_format='dict'，返回值应该是list类型，且每个元素都是dict类型，且所有dict具有相同的键集合
**验证需求: RF.2**

**Property 4: List格式返回类型和结构**
*对于任何*有效数据和return_format='list'，返回值应该是list类型，第一个元素是列名列表，后续元素是数据行列表，且所有行长度相同
**验证需求: RF.3**

**Property 5: JSON格式返回类型和有效性**
*对于任何*有效数据和return_format='json'，返回值应该是str类型，且可以被json.loads()成功解析为list
**验证需求: RF.4**

**Property 6: 格式转换往返一致性**
*对于任何*非空DataFrame和任何有效格式类型（dict、list、json），将DataFrame转换为该格式再转换回DataFrame应该产生等价的数据（相同的行数、列数和值）
**验证需求: RF.5, RF.6, RF.7**

**Property 7: 默认格式行为**
*对于任何*数据获取函数调用，当省略return_format参数时，返回值类型应该与显式指定return_format='dataframe'时相同
**验证需求: RF.9**

### 数据持久化属性

**Property 8: 数据保存往返一致性**
*对于任何*有效的数据（股票信息、K线数据、财务数据、板块数据或交易日历）和对应的数据类型，保存到数据库后再查询应该返回等价的数据
**验证需求: 4.2.3, 4.2.4, 4.2.5, 4.2.6, 4.2.7**

**Property 9: 数据更新幂等性**
*对于任何*数据记录，多次保存相同的数据应该在数据库中只产生一条记录（无重复）
**验证需求: 4.2.8**

**Property 10: 数据表创建完整性**
*对于任何*定义的数据表集合，调用创建表功能后，所有表都应该在数据库中存在
**验证需求: 4.2.2**

### 错误处理属性

**Property 11: 数据库连接失败错误处理**
*对于任何*无效的数据库连接参数，连接尝试应该返回False或抛出异常，并记录错误信息
**验证需求: 4.3.1**

**Property 12: API调用失败错误记录**
*对于任何*导致XtQuant API调用失败的情况，系统应该记录错误日志并返回None或空结果
**验证需求: 4.3.2**

**Property 13: 数据保存失败隔离性**
*对于任何*包含多个数据项的批量保存操作，如果其中一个项保存失败，其他项的保存操作应该不受影响
**验证需求: 4.3.3**

## 错误处理

### 格式转换错误

1. **无效格式类型**
   - 错误：用户提供不支持的format_type
   - 处理：抛出ValueError，提示支持的格式列表
   - 示例：`ValueError: Unsupported format 'xml'. Supported formats: dataframe, dict, list, json`

2. **空数据转换**
   - 错误：尝试转换空DataFrame
   - 处理：返回对应格式的空结构（空list、空json数组等）
   - 不抛出异常，保持函数健壮性

3. **数据类型不兼容**
   - 错误：DataFrame包含无法序列化的对象
   - 处理：尝试转换为字符串，记录警告
   - 如果转换失败，抛出TypeError

### 数据库错误

1. **连接失败**
   - 错误：无法连接到MySQL数据库
   - 处理：记录详细错误信息，返回False
   - 不中断程序执行

2. **表不存在**
   - 错误：尝试保存到不存在的表
   - 处理：自动创建表或返回错误
   - 根据配置决定行为

3. **数据插入失败**
   - 错误：违反约束、类型不匹配等
   - 处理：记录失败记录，继续处理其他数据
   - 返回成功和失败的统计信息

### API调用错误

1. **API不可用**
   - 错误：XtQuant API未初始化或连接断开
   - 处理：返回None，记录错误日志
   - 提示用户检查MiniQMT客户端

2. **参数无效**
   - 错误：股票代码格式错误、日期格式错误等
   - 处理：验证参数，提前返回错误
   - 提供清晰的错误消息

3. **数据不可用**
   - 错误：请求的数据不存在（如未上市股票）
   - 处理：返回空结果，不视为错误
   - 记录信息日志

### 错误处理策略

```python
# 格式转换错误处理示例
def convert(df, format_type):
    if format_type not in SUPPORTED_FORMATS:
        raise ValueError(
            f"Unsupported format '{format_type}'. "
            f"Supported formats: {', '.join(SUPPORTED_FORMATS)}"
        )
    
    if df is None or df.empty:
        return _get_empty_structure(format_type)
    
    try:
        return _convert_to_format(df, format_type)
    except Exception as e:
        logger.error(f"Format conversion failed: {e}")
        raise TypeError(f"Cannot convert data to {format_type}: {e}")

# 数据库错误处理示例
def save_to_database(data, table_name):
    try:
        conn = connect_db()
    except Exception as e:
        logger.error(f"Database connection failed: {e}")
        return False
    
    try:
        # 保存数据
        result = _save_data(conn, data, table_name)
        return result
    except Exception as e:
        logger.error(f"Data save failed: {e}")
        return False
    finally:
        if conn:
            conn.close()
```

## 测试策略

### 双重测试方法

系统采用单元测试和基于属性的测试相结合的方法：

- **单元测试**：验证特定示例、边缘情况和错误条件
- **属性测试**：通过随机输入验证通用属性
- 两者互补，确保全面覆盖

### 单元测试策略

单元测试专注于：

1. **具体示例**
   - 测试已知输入和预期输出
   - 验证典型使用场景
   - 示例：转换包含3行2列的DataFrame到dict格式

2. **边缘情况**
   - 空DataFrame转换
   - 包含null值的数据
   - 包含特殊字符的数据
   - 单行或单列DataFrame

3. **错误条件**
   - 无效格式类型
   - 数据库连接失败
   - API调用失败
   - 参数验证失败

4. **集成点**
   - DataFetcher与FormatConverter的集成
   - DataOutput与多种输入格式的集成
   - 数据库保存和查询的集成

### 基于属性的测试策略

**测试库选择**：使用Python的`hypothesis`库进行基于属性的测试

**测试配置**：
- 每个属性测试最少运行100次迭代
- 使用随机种子确保可重现性
- 每个测试必须引用设计文档中的属性

**标签格式**：
```python
# Feature: xtquant-data-integration, Property 6: 格式转换往返一致性
@given(df=dataframes(), format_type=sampled_from(['dict', 'list', 'json']))
def test_format_roundtrip_consistency(df, format_type):
    # 测试实现
    pass
```

**属性测试覆盖**：

1. **Property 1: 格式类型验证**
   - 生成随机字符串作为format_type
   - 验证无效格式抛出ValueError

2. **Property 2-5: 格式返回类型**
   - 生成随机DataFrame
   - 验证每种格式返回正确的类型和结构

3. **Property 6: 格式转换往返一致性**
   - 生成随机DataFrame
   - 对每种格式执行往返转换
   - 验证数据等价性

4. **Property 7: 默认格式行为**
   - 生成随机参数
   - 比较有无return_format参数的结果

5. **Property 8: 数据保存往返一致性**
   - 生成随机数据记录
   - 保存到数据库并查询
   - 验证数据等价性

6. **Property 9: 数据更新幂等性**
   - 生成随机数据记录
   - 多次保存相同数据
   - 验证数据库中只有一条记录

7. **Property 10: 数据表创建完整性**
   - 生成随机表定义集合
   - 创建表
   - 验证所有表存在

8. **Property 11-13: 错误处理属性**
   - 生成导致错误的输入
   - 验证错误被正确处理

### 数据生成策略

使用hypothesis的策略生成测试数据：

```python
from hypothesis import given, strategies as st
from hypothesis.extra.pandas import dataframes, columns

# DataFrame生成策略
@st.composite
def market_dataframes(draw):
    """生成市场数据DataFrame"""
    n_rows = draw(st.integers(min_value=1, max_value=100))
    return pd.DataFrame({
        'stock_code': draw(st.lists(
            st.text(alphabet=st.characters(whitelist_categories=('Lu', 'Nd')), 
                   min_size=9, max_size=9),
            min_size=n_rows, max_size=n_rows
        )),
        'trade_date': draw(st.lists(
            st.datetimes(min_value=datetime(2020, 1, 1)),
            min_size=n_rows, max_size=n_rows
        )),
        'close': draw(st.lists(
            st.floats(min_value=0.01, max_value=10000.0),
            min_size=n_rows, max_size=n_rows
        )),
        'volume': draw(st.lists(
            st.integers(min_value=0, max_value=1000000000),
            min_size=n_rows, max_size=n_rows
        ))
    })

# 格式类型策略
valid_formats = st.sampled_from(['dataframe', 'dict', 'list', 'json'])
invalid_formats = st.text().filter(
    lambda x: x not in ['dataframe', 'dict', 'list', 'json']
)
```

### 测试组织

```
tests/
├── unit/
│   ├── test_format_converter.py      # FormatConverter单元测试
│   ├── test_data_fetcher.py          # DataFetcher单元测试
│   ├── test_data_output.py           # DataOutput单元测试
│   └── test_integration.py           # 集成测试
├── property/
│   ├── test_format_properties.py     # 格式转换属性测试
│   ├── test_persistence_properties.py # 数据持久化属性测试
│   └── test_error_properties.py      # 错误处理属性测试
└── conftest.py                        # pytest配置和fixtures
```

### 测试执行

```bash
# 运行所有测试
pytest tests/

# 只运行单元测试
pytest tests/unit/

# 只运行属性测试
pytest tests/property/

# 运行特定属性测试
pytest tests/property/test_format_properties.py::test_format_roundtrip_consistency

# 增加属性测试迭代次数
pytest tests/property/ --hypothesis-max-examples=1000
```

### 持续集成

- 所有测试在每次提交时自动运行
- 属性测试使用固定种子确保可重现性
- 测试覆盖率目标：>90%
- 关键路径代码覆盖率：100%
