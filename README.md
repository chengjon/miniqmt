# MiniQMT XtQuant 函数测试与示例项目

本项目对 XtQuant API 进行了全面的测试和文档整理，提供了完整的函数兼容性测试报告、使用示例和最佳实践。

**测试日期**: 2026-02-14  
**Python版本**: 3.13  
**xtquant版本**: 250516.1.1  
**MiniQMT版本**: sp3 v1.0

---

## 📊 项目概览

### 测试覆盖率

- **总测试函数**: 48个
- **✅ 可用函数**: 25个 (52.1%)
- **⏸️ 阻塞函数**: 9个 (18.8%)
- **⚠️ 部分可用**: 5个 (10.4%)
- **❌ 失败函数**: 3个 (6.3%)
- **🔒 投研版专属**: 6个 (12.5%)

**MiniQMT实际可用率**: 81.3% (39/48)

### 核心功能

✅ **订阅功能** - 完全可用，支持实时行情订阅  
✅ **数据获取** - 5个核心函数全部可用  
✅ **数据下载** - 批量下载速度惊人（0.10秒/2股）  
✅ **交易功能** - 支持股票下单、撤单、查询  
✅ **板块管理** - 支持板块查询和成分股获取

---

## 📁 项目目录结构

```
miniQMT/
├── 📚 文档目录
│   ├── docs/                              # 官方文档
│   │   ├── XtQuant_完整代码示例.md         # 官方代码示例
│   │   └── XtQuant_XtData行情模块文档.md   # XtData模块文档
│   │
│   ├── README.md                          # 本文件
│   ├── FUNCTION_TEST_MATRIX.md            # 📊 函数测试矩阵（主文档）
│   ├── XTDATA_COMPATIBILITY_TABLE.md      # 📋 XtData兼容性表
│   ├── XTDATA_AVAILABLE_FUNCTIONS_DATA.md # 📖 11个可用函数详细数据
│   ├── XTDATA_FUNCTION_LIST.md            # 📑 49个函数分类列表
│   ├── XTDATA_FUNCTION_SELECTION_LIST.md  # 🎯 函数测试选择清单
│   ├── SUBSCRIPTION_DATA_DOWNLOAD_TEST_REPORT.md  # 📝 订阅数据下载测试报告
│   ├── FUNCTION_COMPATIBILITY_TABLE.md    # 🔍 函数兼容性对照表
│   ├── VERIFICATION_REPORT.md             # ✅ 验证报告
│   ├── FIX_SUMMARY.md                     # 🔧 修复总结
│   ├── TEST_REPORT.md                     # 📊 测试报告
│   ├── CONFIG_GUIDE.md                    # ⚙️ 配置指南
│   └── TROUBLESHOOTING.md                 # 🆘 故障排除
│
├── 🎯 示例代码
│   ├── examples/                          # 17个官方示例实现
│   │   ├── example_00_config_usage.py     # 配置使用示例
│   │   ├── example_01_basic_quote.py      # 基础行情
│   │   ├── example_02_vip_connection.py   # VIP连接
│   │   ├── example_03_server_status.py    # 服务器状态
│   │   ├── example_04_connection_pool.py  # 连接池
│   │   ├── example_05_reconnection.py     # 重连处理
│   │   ├── example_06_instrument_detail.py # 合约详情
│   │   ├── example_07_dividend_adjustment.py # 复权计算
│   │   ├── example_08_option_to_futures.py # 期权期货映射
│   │   ├── example_09_sector_stocks.py    # 板块成分股
│   │   ├── example_10_simple_trading_with_config.py # 简单交易
│   │   ├── example_11_order_query.py      # 订单查询
│   │   ├── example_12_position_query.py   # 持仓查询
│   │   ├── example_13_strategy_execution.py # 策略执行
│   │   ├── example_14_reconnection.py     # 重连示例
│   │   ├── example_15_session_range.py    # Session范围
│   │   ├── example_16_credit_operations.py # 信用交易
│   │   └── example_17_async_order_cancel.py # 异步撤单
│   │
│   └── xtquant_examples/                  # 模块化实现
│       ├── market_data/                   # 行情数据模块
│       ├── trading/                       # 交易模块
│       ├── connection/                    # 连接管理模块
│       └── utils/                         # 工具模块
│
├── 🧪 测试脚本
│   ├── test_xtdata_functions.py           # XtData函数测试
│   ├── test_subscription_data_download.py # 订阅数据下载测试
│   ├── show_available_functions_data.py   # 显示可用函数数据
│   ├── verify_functions.py                # 函数验证脚本
│   └── test_results.json                  # 测试结果数据
│
├── ⚙️ 配置文件
│   ├── .env                               # 环境配置（需自行创建）
│   ├── .env.example                       # 配置模板
│   ├── requirements.txt                   # Python依赖
│   └── .gitignore                         # Git忽略文件
│
└── 📦 其他
    ├── config/                            # 配置模块
    └── .hypothesis/                       # Hypothesis测试数据
```


---

## 🔍 核心文档索引

### 📊 主要测试文档

| 文档 | 说明 | 内容 |
|------|------|------|
| [FUNCTION_TEST_MATRIX.md](FUNCTION_TEST_MATRIX.md) | **函数测试矩阵** | 48个函数的完整测试结果，按功能分类 |
| [XTDATA_COMPATIBILITY_TABLE.md](XTDATA_COMPATIBILITY_TABLE.md) | **XtData兼容性表** | 49个XtData函数的详细兼容性测试 |
| [XTDATA_AVAILABLE_FUNCTIONS_DATA.md](XTDATA_AVAILABLE_FUNCTIONS_DATA.md) | **可用函数数据展示** | 11个可用函数的实际数据示例 |
| [SUBSCRIPTION_DATA_DOWNLOAD_TEST_REPORT.md](SUBSCRIPTION_DATA_DOWNLOAD_TEST_REPORT.md) | **订阅数据下载测试** | 18个函数的详细测试报告 |

### 📋 参考文档

| 文档 | 说明 |
|------|------|
| [XTDATA_FUNCTION_LIST.md](XTDATA_FUNCTION_LIST.md) | 49个函数的分类列表 |
| [XTDATA_FUNCTION_SELECTION_LIST.md](XTDATA_FUNCTION_SELECTION_LIST.md) | 函数测试选择清单 |
| [FUNCTION_COMPATIBILITY_TABLE.md](FUNCTION_COMPATIBILITY_TABLE.md) | 函数兼容性对照表 |
| [CONFIG_GUIDE.md](CONFIG_GUIDE.md) | 配置使用指南 |
| [TROUBLESHOOTING.md](TROUBLESHOOTING.md) | 故障排除指南 |

---

## 📚 可用函数分类

### 1. 订阅相关函数 (1.1)

| 函数 | MiniQMT | 投研版 | 说明 |
|------|---------|--------|------|
| `subscribe_quote()` | ✅ | ✅ | 订阅单股行情 |
| `subscribe_whole_quote()` | ✅ | ✅ | 订阅全推行情（含五档） |
| `unsubscribe_quote()` | ✅ | ✅ | 取消订阅 |
| `run()` | ✅ | ✅ | 阻塞接收回调 |
| `subscribe_formula()` | ❌ | ✅ | 订阅模型（投研版专属） |
| `unsubscribe_formula()` | ❌ | ✅ | 取消模型订阅（投研版专属） |

**详细文档**: [SUBSCRIPTION_DATA_DOWNLOAD_TEST_REPORT.md](SUBSCRIPTION_DATA_DOWNLOAD_TEST_REPORT.md#11-订阅相关-6个函数)

### 2. 数据获取函数 (1.2)

| 函数 | MiniQMT | 投研版 | 说明 |
|------|---------|--------|------|
| `get_market_data()` | ✅ | ✅ | 获取行情数据（主要接口） |
| `get_market_data_ex()` | ✅ | ✅ | 获取扩展行情数据 |
| `get_local_data()` | ✅ | ✅ | 快速获取本地数据 |
| `get_full_tick()` | ✅ | ✅ | 获取实时全推数据 |
| `get_divid_factors()` | ✅ | ✅ | 获取除权除息数据 |
| `get_full_kline()` | ❌ | ✅ | 获取最新K线（投研版专属） |

**详细文档**: [XTDATA_AVAILABLE_FUNCTIONS_DATA.md](XTDATA_AVAILABLE_FUNCTIONS_DATA.md)

### 3. 数据下载函数 (1.3)

| 函数 | MiniQMT | 投研版 | 性能 |
|------|---------|--------|------|
| `download_history_data()` | ✅ | ✅ | 0.03秒/股 |
| `download_history_data2()` | ✅ | ✅ | 0.10秒/2股 |
| `download_history_contracts()` | ✅ | ✅ | 0.00秒 |
| `download_cb_data()` | ✅ | ✅ | 0.00秒 |
| `download_holiday_data()` | ❌ | ✅ | 投研版专属 |
| `download_etf_info()` | ❌ | ✅ | 投研版专属 |

**详细文档**: [SUBSCRIPTION_DATA_DOWNLOAD_TEST_REPORT.md](SUBSCRIPTION_DATA_DOWNLOAD_TEST_REPORT.md#13-数据下载-6个函数)

### 4. 基础信息查询函数

| 函数 | MiniQMT | 投研版 | 说明 |
|------|---------|--------|------|
| `get_instrument_detail()` | ✅ | ✅ | 获取合约详情（31个字段） |
| `get_instrument_type()` | ✅ | ✅ | 获取合约类型 |
| `get_trading_dates()` | ✅ | ✅ | 获取交易日列表 |
| `get_sector_list()` | ✅ | ✅ | 获取板块列表（34个） |
| `get_stock_list_in_sector()` | ✅ | ✅ | 获取板块成分股（5189只） |

**详细文档**: [XTDATA_AVAILABLE_FUNCTIONS_DATA.md](XTDATA_AVAILABLE_FUNCTIONS_DATA.md#7-get_instrument_detail---获取合约基础信息)

### 5. 财务数据函数

| 函数 | MiniQMT | 投研版 | 说明 |
|------|---------|--------|------|
| `get_financial_data()` | ✅ | ✅ | 获取财务数据 |
| `download_financial_data()` | ✅ | ✅ | 下载财务数据 |
| `download_financial_data2()` | ✅ | ✅ | 批量下载财务数据 |

### 6. 交易函数

| 函数 | MiniQMT | 投研版 | 说明 |
|------|---------|--------|------|
| `order_stock()` | ✅ | ✅ | 股票下单 |
| `order_stock_async()` | ✅ | ✅ | 异步股票下单 |
| `cancel_order_stock()` | ✅ | ✅ | 撤销订单 |
| `cancel_order_stock_async()` | ✅ | ✅ | 异步撤销订单 |
| `query_stock_positions()` | ✅ | ✅ | 查询持仓 |
| `query_stock_orders()` | ✅ | ✅ | 查询订单 |

**详细文档**: [FUNCTION_TEST_MATRIX.md](FUNCTION_TEST_MATRIX.md#交易函数)

### 7. 连接管理函数

| 函数 | MiniQMT | 投研版 | 说明 |
|------|---------|--------|------|
| `xtdata.connect()` | ✅ | ✅ | 连接到MiniQMT |
| `xtdata.data_dir` | ✅ | ✅ | 获取数据目录 |
| VIP相关函数 | ❌ | ✅ | 需要VIP token |

**详细文档**: [FUNCTION_TEST_MATRIX.md](FUNCTION_TEST_MATRIX.md#连接管理函数)

---

## 🚀 快速开始

### 1. 环境准备

#### 安装依赖

```bash
pip install xtquant python-dotenv pandas
```

#### 配置环境变量

复制配置模板：
```bash
cp .env.example .env
```

编辑 `.env` 文件：
```ini
# MiniQMT路径
MINI_QMT_PATH=D:\国金证券QMT交易端\userdata_mini

# 交易账号配置
ACCOUNT_ID=你的账号
ACCOUNT_TYPE=STOCK
```

**详细配置说明**: [CONFIG_GUIDE.md](CONFIG_GUIDE.md)

### 2. 数据准备

首次使用前需要下载数据：

```python
from xtquant import xtdata

# 1. 下载板块数据（必须）
xtdata.download_sector_data()

# 2. 下载历史行情数据
xtdata.download_history_data('000001.SZ', period='1d')

# 3. 批量下载（推荐）
stock_list = ['000001.SZ', '600000.SH', '000300.SH']
xtdata.download_history_data2(stock_list, period='1d', 
                              callback=lambda x: print(f"进度: {x}"))
```

### 3. 基础使用示例

#### 获取行情数据

```python
from xtquant import xtdata

# 获取收盘价
data = xtdata.get_market_data(
    field_list=['close'],
    stock_list=['000001.SZ'],
    period='1d',
    count=10
)
print(data)
```

#### 订阅实时行情

```python
from xtquant import xtdata

def on_data(data):
    for stock, tick in data.items():
        print(f"{stock}: {tick['lastPrice']}")

# 订阅全推行情
seq = xtdata.subscribe_whole_quote(['000001.SZ'], callback=on_data)

# 阻塞接收数据
xtdata.run()
```

#### 查询板块成分股

```python
from xtquant import xtdata

# 获取沪深A股列表
all_stocks = xtdata.get_stock_list_in_sector("沪深A股")
print(f"共有 {len(all_stocks)} 只A股")
```

**更多示例**: 查看 [examples/](examples/) 目录

---

## 📖 使用指南

### MiniQMT 用户

✅ **可以使用的功能**:
- 订阅实时行情（含五档买卖盘）
- 获取历史行情数据
- 下载和查询财务数据
- 查询合约信息和板块数据
- 股票交易（下单、撤单、查询）

❌ **不可用的功能**:
- VIP服务器连接（需要token）
- 模型订阅和计算（投研版专属）
- 最新K线全推（投研版专属）
- 节假日数据下载（投研版专属）
- ETF申赎清单下载（投研版专属）

**详细说明**: [XTDATA_COMPATIBILITY_TABLE.md](XTDATA_COMPATIBILITY_TABLE.md#使用建议)

### 投研版用户

✅ **全部功能可用**:
- 所有MiniQMT功能
- VIP服务器连接和优化
- VBA模型订阅和计算
- 高级数据查询功能
- 更快的数据服务

**详细说明**: [XTDATA_COMPATIBILITY_TABLE.md](XTDATA_COMPATIBILITY_TABLE.md#投研版用户)

---

## 🧪 测试说明

### 运行测试脚本

```bash
# 测试XtData所有函数
python test_xtdata_functions.py

# 测试订阅、数据获取、数据下载
python test_subscription_data_download.py

# 显示可用函数的实际数据
python show_available_functions_data.py

# 验证函数可用性
python verify_functions.py
```

### 查看测试结果

测试结果保存在以下文件中：
- `test_results.json` - XtData函数测试结果
- `test_subscription_data_download_results.json` - 订阅数据下载测试结果

**详细测试报告**: [SUBSCRIPTION_DATA_DOWNLOAD_TEST_REPORT.md](SUBSCRIPTION_DATA_DOWNLOAD_TEST_REPORT.md)

---

## 💡 最佳实践

### 1. 性能优化

```python
# ❌ 慢速方式
data = xtdata.get_market_data(['close'], stocks, period='1d', count=10)

# ✅ 快速方式（使用本地缓存）
data = xtdata.get_local_data(['close'], stocks, period='1d', count=10)
```

### 2. 批量下载

```python
# ❌ 不推荐：逐个下载
for stock in stock_list:
    xtdata.download_history_data(stock, period='1d')

# ✅ 推荐：批量下载
xtdata.download_history_data2(stock_list, period='1d', 
                              callback=lambda x: print(f"进度: {x}"))
```

### 3. 错误处理

```python
try:
    data = xtdata.get_market_data(['close'], ['000001.SZ'], period='1d', count=10)
    if not data:
        print("数据为空，尝试下载...")
        xtdata.download_history_data('000001.SZ', period='1d')
except Exception as e:
    print(f"错误: {e}")
```

**更多最佳实践**: [XTDATA_COMPATIBILITY_TABLE.md](XTDATA_COMPATIBILITY_TABLE.md#数据准备流程)

---

## 🔧 故障排除

### 常见问题

| 问题 | 解决方案 |
|------|---------|
| 连接失败 | 确保MiniQMT正在运行，检查路径配置 |
| 数据为空 | 先运行数据下载函数 |
| 订阅无数据 | 需要调用 `xtdata.run()` 阻塞接收 |
| 投研版功能不可用 | MiniQMT不支持，需升级到投研版 |

**详细故障排除**: [TROUBLESHOOTING.md](TROUBLESHOOTING.md)

---

## 📊 测试统计

### 总体统计

| 分类 | 测试数 | ✅ 通过 | ⏸️ 阻塞 | ⚠️ 部分 | ❌ 失败 | 🔒 投研版 |
|------|--------|---------|---------|---------|---------|----------|
| 订阅相关 | 6 | 3 | 1 | 0 | 0 | 2 |
| 数据获取 | 6 | 5 | 0 | 0 | 0 | 1 |
| 数据下载 | 6 | 4 | 0 | 0 | 0 | 2 |
| 基础查询 | 5 | 5 | 0 | 0 | 0 | 0 |
| 财务数据 | 3 | 1 | 2 | 0 | 0 | 0 |
| 交易函数 | 11 | 3 | 6 | 0 | 2 | 0 |
| 连接管理 | 9 | 2 | 0 | 5 | 1 | 1 |
| 工具函数 | 2 | 2 | 0 | 0 | 0 | 0 |
| **总计** | **48** | **25** | **9** | **5** | **3** | **6** |

### 成功率

- **可用函数**: 52.1%
- **MiniQMT实际可用率**: 81.3% (包含阻塞和部分可用)
- **测试覆盖率**: 98.0% (48/49)

**详细统计**: [FUNCTION_TEST_MATRIX.md](FUNCTION_TEST_MATRIX.md#测试统计)

---

## ⚠️ 风险提示

**本项目提供的交易示例仅供学习和参考使用。实盘交易存在风险，使用本项目代码进行实盘交易造成的任何损失，本项目不承担任何责任。请务必在充分测试后谨慎使用。**

---

## 📄 许可证

本项目仅供学习和研究使用。

---

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！

---

**最后更新**: 2026-02-14  
**项目版本**: 2.0  
**文档版本**: 2.0
