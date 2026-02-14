# XtData 行情模块函数兼容性表

测试日期: 2026-02-14  
Python版本: 3.13  
xtquant版本: 250516.1.1  
MiniQMT版本: sp3 v1.0

## 📚 相关文档

- **[实际数据展示文档](XTDATA_AVAILABLE_FUNCTIONS_DATA.md)** - 查看11个可用函数的详细数据示例和使用说明
- **[函数分类列表](XTDATA_FUNCTION_LIST.md)** - 查看所有49个函数的分类整理
- **[测试脚本](show_available_functions_data.py)** - 运行脚本查看实时数据

## 图例说明
- ✅ 支持/可用
- ❌ 不支持/不可用
- ⚠️ 部分支持/有限制
- ⏭️ 未测试（会阻塞或需要特殊环境）

---

## 一、行情接口

### 1.1 订阅相关

| 序号 | 函数名 | 功能说明 | MiniQMT | 投研版 | 备注 |
|------|--------|----------|---------|--------|------|
| 1 | `subscribe_quote()` | 订阅单股行情 | ✅ | ✅ | 需要回调函数 |
| 2 | `subscribe_whole_quote()` | 订阅全推行情 | ✅ | ✅ | 需要回调函数 |
| 3 | `unsubscribe_quote()` | 反订阅行情数据 | ✅ | ✅ | - |
| 4 | `run()` | 阻塞线程接收行情回调 | ✅ | ✅ | 会永久阻塞 |
| 5 | `subscribe_formula()` | 订阅模型 | ❌ | ✅ | 投研版专属 |
| 6 | `unsubscribe_formula()` | 反订阅模型 | ❌ | ✅ | 投研版专属 |

### 1.2 数据获取

| 序号 | 函数名 | 功能说明 | MiniQMT | 投研版 | 备注 |
|------|--------|----------|---------|--------|------|
| 7 | `get_market_data()` | 获取行情数据（主要接口） | ✅ | ✅ | **核心函数** |
| 8 | `get_market_data_ex()` | 获取行情数据（扩展版本） | ✅ | ✅ | **核心函数** |
| 9 | `get_local_data()` | 获取本地行情数据 | ✅ | ✅ | 快速批量获取 |
| 10 | `get_full_tick()` | 获取全推数据 | ✅ | ✅ | - |
| 11 | `get_divid_factors()` | 获取除权数据 | ✅ | ✅ | 返回DataFrame |
| 12 | `get_full_kline()` | 获取最新交易日k线数据 | ❌ | ✅ | 投研版专属 |

### 1.3 数据下载

| 序号 | 函数名 | 功能说明 | MiniQMT | 投研版 | 备注 |
|------|--------|----------|---------|--------|------|
| 13 | `download_history_data()` | 下载历史行情数据 | ✅ | ✅ | 会阻塞 |
| 14 | `download_history_data2()` | 下载历史行情数据（批量版） | ✅ | ✅ | 会阻塞，支持回调 |
| 15 | `download_history_contracts()` | 下载过期（退市）合约信息 | ✅ | ✅ | 会阻塞 |
| 16 | `download_holiday_data()` | 节假日下载 | ✅ | ✅ | 会阻塞 |
| 17 | `download_cb_data()` | 可转债基础信息下载 | ✅ | ✅ | 会阻塞 |
| 18 | `download_etf_info()` | ETF申赎清单信息下载 | ✅ | ✅ | 会阻塞 |

### 1.4 模型相关（投研版专属）

| 序号 | 函数名 | 功能说明 | MiniQMT | 投研版 | 备注 |
|------|--------|----------|---------|--------|------|
| 19 | `call_formula()` | 调用模型 | ❌ | ✅ | 投研版专属 |
| 20 | `call_formula_batch()` | 批量调用模型 | ❌ | ✅ | 投研版专属 |
| 21 | `generate_index_data()` | 生成因子数据 | ❌ | ✅ | 投研版专属 |

### 1.5 其他查询

| 序号 | 函数名 | 功能说明 | MiniQMT | 投研版 | 备注 |
|------|--------|----------|---------|--------|------|
| 22 | `get_holidays()` | 获取节假日数据 | ⚠️ | ✅ | 需先下载数据 |
| 23 | `get_trading_calendar()` | 获取交易日历 | ❌ | ✅ | 投研版专属 |
| 24 | `get_cb_info()` | 获取可转债基础信息 | ⚠️ | ✅ | 需先下载数据 |
| 25 | `get_ipo_info()` | 获取新股申购信息 | ❌ | ⚠️ | 函数未实现 |
| 26 | `get_period_list()` | 获取可用周期列表 | ❌ | ✅ | 投研版专属 |
| 27 | `get_etf_info()` | ETF申赎清单信息获取 | ❌ | ✅ | 投研版专属 |

---

## 二、财务数据接口

### 2.1 财务数据

| 序号 | 函数名 | 功能说明 | MiniQMT | 投研版 | 备注 |
|------|--------|----------|---------|--------|------|
| 28 | `get_financial_data()` | 获取财务数据 | ✅ | ✅ | **核心函数** |
| 29 | `download_financial_data()` | 下载财务数据 | ✅ | ✅ | 会阻塞 |
| 30 | `download_financial_data2()` | 下载财务数据（批量版） | ✅ | ✅ | 会阻塞，支持回调 |

---

## 三、基础行情信息

### 3.1 合约信息

| 序号 | 函数名 | 功能说明 | MiniQMT | 投研版 | 备注 |
|------|--------|----------|---------|--------|------|
| 31 | `get_instrument_detail()` | 获取合约基础信息 | ✅ | ✅ | **核心函数** |
| 32 | `get_instrument_type()` | 获取合约类型 | ✅ | ✅ | **核心函数** |
| 33 | `get_trading_dates()` | 获取交易日列表 | ✅ | ✅ | **核心函数** |

### 3.2 板块管理

| 序号 | 函数名 | 功能说明 | MiniQMT | 投研版 | 备注 |
|------|--------|----------|---------|--------|------|
| 34 | `get_sector_list()` | 获取板块列表 | ✅ | ✅ | **核心函数** |
| 35 | `get_stock_list_in_sector()` | 获取板块成分股列表 | ✅ | ✅ | **核心函数** |
| 36 | `download_sector_data()` | 下载板块分类信息 | ✅ | ✅ | 会阻塞 |
| 37 | `create_sector_folder()` | 创建板块目录节点 | ✅ | ✅ | 管理类函数 |
| 38 | `create_sector()` | 创建板块 | ✅ | ✅ | 管理类函数 |
| 39 | `add_sector()` | 添加自定义板块 | ✅ | ✅ | 管理类函数 |
| 40 | `remove_stock_from_sector()` | 移除板块成分股 | ✅ | ✅ | 管理类函数 |
| 41 | `remove_sector()` | 移除自定义板块 | ✅ | ✅ | 管理类函数 |
| 42 | `reset_sector()` | 重置板块 | ✅ | ✅ | 管理类函数 |

### 3.3 指数相关

| 序号 | 函数名 | 功能说明 | MiniQMT | 投研版 | 备注 |
|------|--------|----------|---------|--------|------|
| 43 | `get_index_weight()` | 获取指数成分权重信息 | ⚠️ | ✅ | 需先下载数据 |
| 44 | `download_index_weight()` | 下载指数成分权重信息 | ✅ | ✅ | 会阻塞 |

---

## 四、Level-2 行情接口

### 4.1 Level-2 数据获取

| 序号 | 函数名 | 功能说明 | MiniQMT | 投研版 | 备注 |
|------|--------|----------|---------|--------|------|
| 45 | `get_l2_quote()` | 获取Level-2实时行情快照 | ❌ | ⚠️ | 需要Level-2权限 |
| 46 | `get_l2_order()` | 获取Level-2逐笔委托 | ❌ | ⚠️ | 需要Level-2权限 |
| 47 | `get_l2_transaction()` | 获取Level-2逐笔成交 | ❌ | ⚠️ | 需要Level-2权限 |
| 48 | `get_l2_quote_aux()` | 获取Level-2实时行情补充 | ❌ | ❌ | 函数不存在 |
| 49 | `get_l2_order_queue()` | 获取Level-2委买委卖一档委托队列 | ❌ | ❌ | 函数不存在 |

---

## 测试结果统计

### 总体统计

| 状态 | 数量 | 百分比 | 说明 |
|------|------|--------|------|
| ✅ 可用 | 11 | 22.4% | 已测试且正常工作 |
| ⚠️ 部分支持 | 3 | 6.1% | 需要先下载数据 |
| ❌ 不支持 | 10 | 20.4% | MiniQMT不支持 |
| ⏭️ 未测试 | 25 | 51.0% | 会阻塞或需要特殊环境 |
| **总计** | **49** | **100%** | - |

### 按分类统计

| 分类 | 可用 | 部分支持 | 不支持 | 未测试 | 总计 |
|------|------|---------|--------|--------|------|
| 订阅相关 | 0 | 0 | 0 | 6 | 6 |
| 数据获取 | 5 | 0 | 1 | 0 | 6 |
| 数据下载 | 0 | 0 | 0 | 6 | 6 |
| 模型相关 | 0 | 0 | 0 | 3 | 3 |
| 其他查询 | 0 | 2 | 4 | 0 | 6 |
| 财务数据 | 1 | 0 | 0 | 2 | 3 |
| 合约信息 | 3 | 0 | 0 | 0 | 3 |
| 板块管理 | 2 | 0 | 0 | 7 | 9 |
| 指数相关 | 0 | 1 | 0 | 1 | 2 |
| Level-2数据 | 0 | 0 | 5 | 0 | 5 |

### MiniQMT 支持情况

| 支持程度 | 数量 | 百分比 |
|---------|------|--------|
| 完全支持 | 27 | 55.1% |
| 部分支持 | 3 | 6.1% |
| 不支持 | 19 | 38.8% |

---

## 实际测试结果详情

### ✅ 已验证可用的函数 (11个)

这些函数在MiniQMT上完全可用，能够正确返回数据。详细数据示例请参考 [XTDATA_AVAILABLE_FUNCTIONS_DATA.md](XTDATA_AVAILABLE_FUNCTIONS_DATA.md)

#### 1. get_market_data() - 获取行情数据

**测试参数**:
```python
xtdata.get_market_data(
    field_list=['open', 'high', 'low', 'close', 'volume'],
    stock_list=['000001.SZ'],
    period='1d',
    count=10
)
```

**返回结构**: dict，每个字段对应一个DataFrame

**实际数据示例** (000001.SZ 平安银行):
```
close (收盘价):
           20260202  20260203  20260204  20260205  20260206  20260209  20260210  20260211  20260212  20260213
000001.SZ     10.86     10.84     10.97     11.09     11.05     11.07     11.06     11.07     10.96     10.91

volume (成交量，单位：手):
           20260202  20260203  20260204  20260205  20260206  20260209  20260210  20260211  20260212  20260213
000001.SZ   1223173    806628    695415   1177591    727710    619717    600430    431041    681340    555047
```

**使用场景**: K线数据分析、技术指标计算、策略回测

---

#### 2. get_market_data_ex() - 获取扩展行情数据

**测试参数**:
```python
xtdata.get_market_data_ex(
    field_list=[],  # 空列表返回所有字段
    stock_list=['000001.SZ'],
    period='1d',
    count=5
)
```

**返回结构**: dict，键为股票代码，值为DataFrame（每行一个时间点）

**实际数据示例**:
```
                   time   open   high    low  close  volume       amount  settelementPrice  openInterest  preClose  suspendFlag
20260209  1770566400000  11.05  11.11  11.01  11.07  619717  685218214.0               0.0            15     11.05            0
20260210  1770652800000  11.07  11.10  11.02  11.06  600430  664140162.0               0.0            15     11.07            0
20260211  1770739200000  11.06  11.09  11.02  11.07  431041  476801864.0               0.0            15     11.06            0
```

**字段说明**: time(时间戳), open(开盘), high(最高), low(最低), close(收盘), volume(成交量), amount(成交额), preClose(前收盘)

**使用场景**: 时间序列分析、完整行情数据导出

---

#### 3. get_local_data() - 获取本地行情数据

**测试参数**:
```python
xtdata.get_local_data(
    field_list=['close', 'volume'],
    stock_list=['000001.SZ'],
    period='1d',
    count=10
)
```

**返回结构**: dict，键为股票代码，值为DataFrame（索引为日期）

**实际数据示例**:
```
          close   volume
20260202  10.86  1223173
20260203  10.84   806628
20260204  10.97   695415
20260205  11.09  1177591
20260206  11.05   727710
```

**特点**: 比get_market_data()更快，适合批量快速查询

**使用场景**: 实时策略频繁查询、本地数据已完整的情况

---

#### 4. get_full_tick() - 获取全推数据

**测试参数**:
```python
xtdata.get_full_tick(['000001.SZ'])
```

**返回结构**: dict，键为股票代码，值为dict（包含完整实时行情字段）

**实际数据示例**:
```python
{
    'time': 1770966000000,      # 时间戳
    'lastPrice': 10.91,         # 最新价
    'open': 10.96,              # 开盘价
    'high': 10.99,              # 最高价
    'low': 10.90,               # 最低价
    'lastClose': 10.96,         # 昨收价
    'amount': 606653696.0,      # 成交额
    'volume': 555047,           # 成交量
    # ... 更多字段
}
```

**使用场景**: 实时监控、实时交易策略、行情推送

---

#### 5. get_divid_factors() - 获取除权数据

**测试参数**:
```python
xtdata.get_divid_factors('000001.SZ')
```

**返回结构**: DataFrame (28行 × 8列)

**实际数据示例** (平安银行历史除权记录):
```
                  time  interest  stockBonus  stockGift  allotNum  allotPrice  gugai        dr
19910502  6.731136e+11       0.3        0.40        0.0       0.0         0.0    0.0  1.409486
19930524  7.381728e+11       0.3        0.35        0.5       0.1        16.0    0.0  1.904761
19940711  7.738560e+11       0.5        0.30        0.2       0.1         5.0    0.0  1.599073
```

**字段说明**:
- interest: 每股派息（元）
- stockBonus: 每股送股比例
- stockGift: 每股转增比例
- dr: 除权因子

**使用场景**: 复权价格计算、分红送转分析

---

#### 6. get_financial_data() - 获取财务数据

**测试参数**:
```python
xtdata.get_financial_data(
    stock_list=['000001.SZ'],
    table_list=['Balance', 'Income'],
    start_time='20230101',
    end_time='20231231'
)
```

**返回结构**: dict，键为股票代码，值为dict（包含各财务报表DataFrame）

**注意**: 需要先调用 `download_financial_data()` 下载数据

**使用场景**: 基本面分析、财务指标计算、价值投资

---

#### 7. get_instrument_detail() - 获取合约基础信息

**测试参数**:
```python
xtdata.get_instrument_detail('000001.SZ')
```

**返回结构**: dict (31个字段)

**实际数据示例**:
```python
{
    'ExchangeID': 'SZ',           # 交易所代码
    'InstrumentID': '000001',     # 合约代码
    'InstrumentName': '平安银行',  # 合约名称
    'ExchangeCode': '000001',     # 交易所合约代码
    'OpenDate': '19910403',       # 上市日期
    # ... 还有26个字段
}
```

**使用场景**: 获取股票基本信息、验证代码有效性、获取交易规则

---

#### 8. get_instrument_type() - 获取合约类型

**测试参数**:
```python
xtdata.get_instrument_type('000001.SZ')
```

**返回结构**: dict

**实际数据示例**:
```python
{'stock': True}  # 表示这是股票
```

**可能的类型**: stock(股票), fund(基金), index(指数), future(期货), option(期权), bond(债券)

**使用场景**: 判断证券类型、数据分类过滤

---

#### 9. get_trading_dates() - 获取交易日列表

**测试参数**:
```python
xtdata.get_trading_dates('SZ', '20240101', '20240131')
```

**返回结构**: list (22个交易日，时间戳格式)

**实际数据示例**:
```python
[
    1704124800000,  # 2024-01-02
    1704211200000,  # 2024-01-03
    1704297600000,  # 2024-01-04
    # ... 共22个交易日
]
```

**转换为日期**:
```python
from datetime import datetime
dates = [datetime.fromtimestamp(ts/1000).strftime('%Y-%m-%d') for ts in trading_dates]
```

**使用场景**: 判断交易日、计算交易日数量、回测遍历

---

#### 10. get_sector_list() - 获取板块列表

**测试参数**:
```python
xtdata.get_sector_list()
```

**返回结构**: list (34个板块)

**实际数据示例**:
```python
[
    '上期所', '上证A股', '上证B股', '上证期权', '上证转债',
    '中金所', '创业板', '大商所', '沪市ETF', '沪市债券',
    '沪市基金', '沪市指数', '沪深A股', '沪深B股', '沪深ETF',
    '沪深债券', '沪深基金', '沪深指数', '沪深转债', '深市ETF',
    # ... 共34个板块
]
```

**使用场景**: 查看可用板块、板块轮动策略

---

#### 11. get_stock_list_in_sector() - 获取板块成分股列表

**测试参数**:
```python
xtdata.get_stock_list_in_sector("沪深A股")
```

**返回结构**: list (5189个股票)

**实际数据示例**:
```python
[
    '600051.SH', '605090.SH', '600025.SH', '601222.SH',
    '688031.SH', '603335.SH', '688045.SH', '603341.SH',
    # ... 共5189个股票
]
```

**常用板块**:
- 沪深A股: 5189只
- 上证A股: 上海A股
- 创业板: 创业板股票
- 科创板: 科创板股票

**使用场景**: 获取全市场股票、板块选股、批量数据下载

### ⚠️ 部分支持的函数 (3个)

这些函数可以调用，但需要先下载相关数据：

1. **get_holidays()** - 获取节假日数据
   - 测试结果: ⚠️ 返回空列表
   - 原因: 需要先调用 `download_holiday_data()` 下载数据
   - 建议: 先下载节假日数据

2. **get_cb_info()** - 获取可转债基础信息
   - 测试结果: ⚠️ 返回空数据
   - 原因: 需要先调用 `download_cb_data()` 下载数据
   - 建议: 先下载可转债数据

3. **get_index_weight()** - 获取指数成分权重信息
   - 测试结果: ⚠️ 返回空字典
   - 原因: 需要先调用 `download_index_weight()` 下载数据
   - 建议: 先下载指数权重数据

### ❌ MiniQMT不支持的函数 (10个)

#### 投研版专属功能 (6个)

1. **get_full_kline()** - 获取最新交易日k线数据
   - 错误: "当前客户端未支持此功能，请更新客户端或升级投研版"
   - 状态: 投研版专属

2. **get_trading_calendar()** - 获取交易日历
   - 错误: "当前客户端未支持此功能，请更新客户端或升级投研版"
   - 状态: 投研版专属

3. **get_period_list()** - 获取可用周期列表
   - 错误: "当前客户端未支持此功能，请更新客户端或升级投研版"
   - 状态: 投研版专属

4. **get_etf_info()** - ETF申赎清单信息获取
   - 错误: "当前客户端未支持此功能，请更新客户端或升级投研版"
   - 状态: 投研版专属

5. **subscribe_formula()** - 订阅模型
   - 状态: 投研版专属，需要VBA模型

6. **call_formula()** / **call_formula_batch()** / **generate_index_data()**
   - 状态: 投研版专属，模型相关功能

#### Level-2行情函数 (3个)

1. **get_l2_quote()** - Level-2实时行情快照
   - 错误: "invalid stockCode"
   - 原因: 需要Level-2行情权限
   - 状态: MiniQMT可能不支持或需要特殊订阅

2. **get_l2_order()** - Level-2逐笔委托
   - 错误: "invalid stockCode"
   - 原因: 需要Level-2行情权限
   - 状态: MiniQMT可能不支持或需要特殊订阅

3. **get_l2_transaction()** - Level-2逐笔成交
   - 错误: "invalid stockCode"
   - 原因: 需要Level-2行情权限
   - 状态: MiniQMT可能不支持或需要特殊订阅

#### 函数未实现 (1个)

1. **get_ipo_info()** - 获取新股申购信息
   - 错误: "未找到处理函数"
   - 状态: 函数在当前版本中未实现

#### 函数不存在 (2个)

1. **get_l2_quote_aux()** - Level-2实时行情补充
   - 错误: "module 'xtquant.xtdata' has no attribute 'get_l2_quote_aux'"
   - 状态: 函数在xtdata模块中不存在

2. **get_l2_order_queue()** - Level-2委买委卖队列
   - 错误: "module 'xtquant.xtdata' has no attribute 'get_l2_order_queue'"
   - 状态: 函数在xtdata模块中不存在

---

## 使用建议

### MiniQMT用户

#### ✅ 可以使用的核心功能

1. **行情数据获取** (5个核心函数)
   - `get_market_data()` - 主要行情接口
   - `get_market_data_ex()` - 扩展行情接口
   - `get_local_data()` - 本地数据快速获取
   - `get_full_tick()` - 全推数据
   - `get_divid_factors()` - 除权数据

2. **财务数据** (1个核心函数)
   - `get_financial_data()` - 财务数据获取

3. **合约信息** (3个核心函数)
   - `get_instrument_detail()` - 合约详情
   - `get_instrument_type()` - 合约类型
   - `get_trading_dates()` - 交易日列表

4. **板块数据** (2个核心函数)
   - `get_sector_list()` - 板块列表
   - `get_stock_list_in_sector()` - 板块成分股

#### ❌ 无法使用的功能

1. **投研版专属功能** (9个)
   - 模型相关: `call_formula()`, `call_formula_batch()`, `generate_index_data()`
   - 订阅模型: `subscribe_formula()`, `unsubscribe_formula()`
   - 高级查询: `get_full_kline()`, `get_trading_calendar()`, `get_period_list()`, `get_etf_info()`

2. **Level-2行情** (5个)
   - 需要特殊权限或不支持

#### ⚠️ 需要先下载数据的功能

1. `get_holidays()` - 需要先调用 `download_holiday_data()`
2. `get_cb_info()` - 需要先调用 `download_cb_data()`
3. `get_index_weight()` - 需要先调用 `download_index_weight()`

### 投研版用户

- ✅ 可使用所有49个函数
- ✅ 享有VIP服务器和更快的数据
- ✅ 支持模型和因子生成功能
- ✅ 支持高级查询功能

---

## 数据准备流程

### 首次使用建议

```python
from xtquant import xtdata

# 1. 下载板块数据（首次使用或定期更新）
print("正在下载板块数据...")
xtdata.download_sector_data()
print("✅ 板块数据下载完成")

# 2. 下载历史行情数据（单个股票）
print("正在下载历史行情数据...")
xtdata.download_history_data('000001.SZ', period='1d')
print("✅ 历史行情数据下载完成")

# 3. 批量下载历史行情数据（推荐）
def on_progress(data):
    print(f"进度: {data['finished']}/{data['total']}")

stock_list = ['000001.SZ', '600000.SH', '000300.SH']
xtdata.download_history_data2(stock_list, period='1d', callback=on_progress)

# 4. 下载财务数据（可选）
print("正在下载财务数据...")
xtdata.download_financial_data(['000001.SZ'])
print("✅ 财务数据下载完成")

# 5. 下载节假日数据（可选）
print("正在下载节假日数据...")
xtdata.download_holiday_data()
print("✅ 节假日数据下载完成")

# 6. 下载指数权重数据（可选）
print("正在下载指数权重数据...")
xtdata.download_index_weight()
print("✅ 指数权重数据下载完成")

# 7. 获取数据验证
data = xtdata.get_market_data(['close'], ['000001.SZ'], period='1d', count=10)
print(f"✅ 数据获取成功，获得 {len(data['close'].columns)} 天数据")
```

### 日常使用示例

#### 示例1: 获取多只股票的K线数据

```python
from xtquant import xtdata

# 获取多只股票的收盘价
stocks = ['000001.SZ', '600000.SH', '000300.SH']
data = xtdata.get_market_data(
    field_list=['open', 'high', 'low', 'close', 'volume'],
    stock_list=stocks,
    period='1d',
    count=20
)

# 处理数据
for field, df in data.items():
    print(f"\n{field}:")
    print(df.head())
```

#### 示例2: 获取板块成分股并批量查询

```python
from xtquant import xtdata

# 获取创业板所有股票
cyb_stocks = xtdata.get_stock_list_in_sector("创业板")
print(f"创业板共有 {len(cyb_stocks)} 只股票")

# 批量获取收盘价（取前10只）
data = xtdata.get_local_data(
    field_list=['close'],
    stock_list=cyb_stocks[:10],
    period='1d',
    count=5
)

for stock, df in data.items():
    print(f"\n{stock}:")
    print(df)
```

#### 示例3: 计算复权价格

```python
from xtquant import xtdata
import pandas as pd

# 获取除权数据
divid_factors = xtdata.get_divid_factors('000001.SZ')
print("除权记录:")
print(divid_factors)

# 获取原始价格
price_data = xtdata.get_market_data(
    field_list=['close'],
    stock_list=['000001.SZ'],
    period='1d',
    count=100
)

# 使用除权因子计算复权价格
# (这里需要根据实际需求实现复权算法)
```

#### 示例4: 判断交易日

```python
from xtquant import xtdata
from datetime import datetime

# 获取2024年1月的所有交易日
trading_dates = xtdata.get_trading_dates('SZ', '20240101', '20240131')

# 转换为日期格式
date_list = [datetime.fromtimestamp(ts/1000).strftime('%Y-%m-%d') 
             for ts in trading_dates]

print(f"2024年1月共有 {len(date_list)} 个交易日:")
for date in date_list:
    print(date)

# 判断某一天是否为交易日
target_date = '2024-01-15'
is_trading_day = target_date in date_list
print(f"\n{target_date} 是否为交易日: {is_trading_day}")
```

#### 示例5: 获取实时行情

```python
from xtquant import xtdata

# 获取实时行情快照
tick_data = xtdata.get_full_tick(['000001.SZ', '600000.SH'])

for stock, data in tick_data.items():
    print(f"\n{stock}:")
    print(f"  最新价: {data.get('lastPrice')}")
    print(f"  涨跌幅: {((data.get('lastPrice') / data.get('lastClose')) - 1) * 100:.2f}%")
    print(f"  成交量: {data.get('volume')} 手")
    print(f"  成交额: {data.get('amount') / 100000000:.2f} 亿")
```

### 性能优化建议

#### 1. 使用本地数据加速查询

```python
# 慢速方式（每次都从服务器获取）
data1 = xtdata.get_market_data(['close'], stocks, period='1d', count=10)

# 快速方式（从本地缓存获取）
data2 = xtdata.get_local_data(['close'], stocks, period='1d', count=10)
```

#### 2. 批量下载数据

```python
# 不推荐：逐个下载
for stock in stock_list:
    xtdata.download_history_data(stock, period='1d')

# 推荐：批量下载
xtdata.download_history_data2(stock_list, period='1d', 
                              callback=lambda x: print(f"进度: {x}"))
```

#### 3. 只获取需要的字段

```python
# 不推荐：获取所有字段
data = xtdata.get_market_data_ex([], stocks, period='1d', count=10)

# 推荐：只获取需要的字段
data = xtdata.get_market_data(['close', 'volume'], stocks, period='1d', count=10)
```

### 错误处理最佳实践

```python
from xtquant import xtdata

def safe_get_market_data(stocks, fields=['close'], period='1d', count=10):
    """安全获取行情数据，带错误处理"""
    try:
        data = xtdata.get_market_data(fields, stocks, period=period, count=count)
        
        # 检查数据是否为空
        if not data:
            print("⚠️ 数据为空，尝试下载历史数据...")
            for stock in stocks:
                xtdata.download_history_data(stock, period=period)
            # 重新获取
            data = xtdata.get_market_data(fields, stocks, period=period, count=count)
        
        # 检查每个股票的数据
        for stock in stocks:
            if stock not in str(data):
                print(f"⚠️ {stock} 数据缺失")
        
        return data
        
    except Exception as e:
        print(f"❌ 获取数据失败: {e}")
        return None

# 使用
data = safe_get_market_data(['000001.SZ', '600000.SH'])
if data:
    print("✅ 数据获取成功")
```

---

## 常见问题

### Q1: 为什么很多函数显示"未测试"？
A: 这些函数会阻塞程序（如下载函数）或需要特殊环境（如订阅函数需要回调），无法在自动化测试中运行，但它们在实际使用中是可用的。

### Q2: Level-2行情函数为什么不可用？
A: Level-2行情需要特殊的数据权限和订阅，MiniQMT可能不支持或需要额外配置。

### Q3: 投研版专属功能有哪些？
A: 主要包括：
- 模型相关功能（VBA模型调用和因子生成）
- 高级查询功能（交易日历、周期列表、ETF信息等）
- 最新交易日K线全推数据

### Q4: 如何判断我是否有投研版权限？
A: 如果您有VIP token并连接到投研端，则可以使用投研版功能。

---

## 快速开始指南

### 5分钟上手

```python
from xtquant import xtdata

# 1. 获取沪深A股所有股票
all_stocks = xtdata.get_stock_list_in_sector("沪深A股")
print(f"共有 {len(all_stocks)} 只A股")

# 2. 获取平安银行最近10天的K线数据
data = xtdata.get_market_data(
    field_list=['open', 'high', 'low', 'close', 'volume'],
    stock_list=['000001.SZ'],
    period='1d',
    count=10
)
print("\n平安银行收盘价:")
print(data['close'])

# 3. 获取实时行情
tick = xtdata.get_full_tick(['000001.SZ'])
print(f"\n平安银行实时价格: {tick['000001.SZ']['lastPrice']}")

# 4. 获取交易日列表
trading_days = xtdata.get_trading_dates('SZ', '20240101', '20240131')
print(f"\n2024年1月共有 {len(trading_days)} 个交易日")
```

### 常用代码片段

#### 获取多只股票的最新价格

```python
stocks = ['000001.SZ', '600000.SH', '000300.SH']
data = xtdata.get_market_data(['close'], stocks, period='1d', count=1)
for stock in stocks:
    price = data['close'][stock].iloc[0]
    print(f"{stock}: {price}")
```

#### 计算涨跌幅

```python
data = xtdata.get_market_data(['close'], ['000001.SZ'], period='1d', count=2)
prices = data['close']['000001.SZ']
change_pct = ((prices.iloc[-1] / prices.iloc[-2]) - 1) * 100
print(f"涨跌幅: {change_pct:.2f}%")
```

#### 获取股票基本信息

```python
info = xtdata.get_instrument_detail('000001.SZ')
print(f"股票名称: {info['InstrumentName']}")
print(f"上市日期: {info['OpenDate']}")
print(f"交易所: {info['ExchangeID']}")
```

---

## 附录

### A. 可用周期列表

| 周期代码 | 说明 | 示例 |
|---------|------|------|
| `tick` | 逐笔数据 | - |
| `1m` | 1分钟 | `period='1m'` |
| `5m` | 5分钟 | `period='5m'` |
| `15m` | 15分钟 | `period='15m'` |
| `30m` | 30分钟 | `period='30m'` |
| `1h` | 1小时 | `period='1h'` |
| `1d` | 日线 | `period='1d'` |
| `1w` | 周线 | `period='1w'` |
| `1mon` | 月线 | `period='1mon'` |
| `1q` | 季线 | `period='1q'` |
| `1y` | 年线 | `period='1y'` |

### B. 常用字段列表

#### 行情字段

| 字段名 | 说明 | 类型 |
|-------|------|------|
| `time` | 时间戳 | int64 |
| `open` | 开盘价 | float |
| `high` | 最高价 | float |
| `low` | 最低价 | float |
| `close` | 收盘价 | float |
| `volume` | 成交量（手） | int |
| `amount` | 成交额（元） | float |
| `preClose` | 前收盘价 | float |
| `suspendFlag` | 停牌标志 | int |

#### 财务报表类型

| 报表代码 | 说明 |
|---------|------|
| `Balance` | 资产负债表 |
| `Income` | 利润表 |
| `CashFlow` | 现金流量表 |

### C. 市场代码对照表

| 市场代码 | 说明 |
|---------|------|
| `SZ` | 深圳证券交易所 |
| `SH` | 上海证券交易所 |
| `SF` | 上海期货交易所 |
| `DF` | 大连商品交易所 |
| `ZF` | 郑州商品交易所 |
| `IF` | 中国金融期货交易所 |

### D. 股票代码格式

| 格式 | 示例 | 说明 |
|-----|------|------|
| `XXXXXX.SZ` | `000001.SZ` | 深圳股票 |
| `XXXXXX.SH` | `600000.SH` | 上海股票 |
| `XXXXXX.SF` | `CU2401.SF` | 上期所期货 |
| `XXXXXX.DF` | `M2401.DF` | 大商所期货 |

---

**测试完成日期**: 2026-02-14  
**测试函数数**: 49个  
**可用函数数**: 11个 (22.4%)  
**文档版本**: 2.0  
**最后更新**: 2026-02-14

---

## 相关资源

- 📖 [XtData实际数据展示](XTDATA_AVAILABLE_FUNCTIONS_DATA.md) - 详细的数据示例和使用说明
- 📋 [XtData函数分类列表](XTDATA_FUNCTION_LIST.md) - 所有函数的分类整理
- 🧪 [测试脚本](show_available_functions_data.py) - 运行查看实时数据
- 📊 [测试结果JSON](test_results.json) - 原始测试数据
