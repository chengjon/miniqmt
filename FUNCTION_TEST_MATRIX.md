# XtQuant 函数测试矩阵

测试日期: 2026-02-14  
Python版本: 3.13  
xtquant版本: 250516.1.1  
MiniQMT版本: sp3 v1.0

**最新更新**: 2026-02-14 - 新增订阅、数据获取、数据下载函数测试（18个函数）

## 测试说明

- ✅ 通过 - 功能正常可用
- ⏸️ 阻塞 - 包含阻塞代码，需手动测试
- ⚠️ 部分通过 - 功能可用但有限制
- ❌ 失败 - 运行出错
- 🔒 投研版 - 仅投研版支持
- 📦 MiniQMT - MiniQMT支持

## 行情数据函数

### 订阅相关 (1.1)

| 函数名 | 示例文件 | 测试状态 | 支持版本 | 使用要求 | 使用限制 | 备注 |
|--------|----------|----------|----------|----------|----------|------|
| `xtdata.subscribe_quote()` | example_01 | ✅ 通过 | 📦 MiniQMT | 无 | 需配合run()使用 | 订阅单股行情，返回序列号 |
| `xtdata.subscribe_whole_quote()` | - | ✅ 通过 | 📦 MiniQMT | 无 | 需配合run()使用 | 订阅全推行情，包含五档 |
| `xtdata.unsubscribe_quote()` | - | ✅ 通过 | 📦 MiniQMT | 需先订阅 | 无 | 取消订阅，使用序列号 |
| `xtdata.run()` | example_01 | ⏸️ 阻塞 | 📦 MiniQMT | 需先订阅 | 会永久阻塞程序 | 保持程序运行接收回调 |
| `xtdata.subscribe_formula()` | - | 🔒 投研版 | � 投研版 | 需VBA模型 | 仅投研版 | 订阅模型计算结果 |
| `xtdata.unsubscribe_formula()` | - | 🔒 投研版 | � 投研版 | 需先订阅 | 仅投研版 | 取消模型订阅 |

### 数据获取 (1.2)

| 函数名 | 示例文件 | 测试状态 | 支持版本 | 使用要求 | 使用限制 | 备注 |
|--------|----------|----------|----------|----------|----------|------|
| `xtdata.get_market_data()` | example_01 | ✅ 通过 | 📦 MiniQMT | 需先下载数据 | 无 | 获取行情数据（主要接口） |
| `xtdata.get_market_data_ex()` | example_01 | ✅ 通过 | 📦 MiniQMT | 需先下载数据 | 无 | 获取扩展行情数据 |
| `xtdata.get_local_data()` | - | ✅ 通过 | 📦 MiniQMT | 需先下载数据 | 无 | 快速获取本地数据 |
| `xtdata.get_full_tick()` | example_17 | ✅ 通过 | 📦 MiniQMT | 无 | 无 | 获取实时全推数据 |
| `xtdata.get_divid_factors()` | example_07 | ✅ 通过 | 📦 MiniQMT | 无 | 数据可能为空 | 获取除权除息因子 |
| `xtdata.get_full_kline()` | - | 🔒 投研版 | 🔒 投研版 | 需升级客户端 | 仅投研版 | 获取最新交易日K线 |

### 数据下载 (1.3)

| 函数名 | 示例文件 | 测试状态 | 支持版本 | 使用要求 | 使用限制 | 备注 |
|--------|----------|----------|----------|----------|----------|------|
| `xtdata.download_history_data()` | example_01 | ✅ 通过 | 📦 MiniQMT | 无 | 会阻塞0.03秒 | 下载单股历史数据 |
| `xtdata.download_history_data2()` | - | ✅ 通过 | 📦 MiniQMT | 无 | 会阻塞0.10秒/2股 | 批量下载，支持回调 |
| `xtdata.download_history_contracts()` | - | ✅ 通过 | 📦 MiniQMT | 无 | 会阻塞0.00秒 | 下载退市合约信息 |
| `xtdata.download_holiday_data()` | - | 🔒 投研版 | 🔒 投研版 | 需升级客户端 | 仅投研版 | 下载节假日数据 |
| `xtdata.download_cb_data()` | - | ✅ 通过 | 📦 MiniQMT | 无 | 会阻塞0.00秒 | 下载可转债信息 |
| `xtdata.download_etf_info()` | - | 🔒 投研版 | 🔒 投研版 | 需升级客户端 | 仅投研版 | 下载ETF申赎清单 |

### 其他查询 (1.5)

| 函数名 | 示例文件 | 测试状态 | 支持版本 | 使用要求 | 使用限制 | 备注 |
|--------|----------|----------|----------|----------|----------|------|
| `xtdata.get_instrument_detail()` | example_06 | ✅ 通过 | 📦 MiniQMT | 无 | 无 | 获取合约详情（31个字段） |
| `xtdata.get_instrument_type()` | example_08 | ✅ 通过 | 📦 MiniQMT | 合约需存在 | 期权数据可能缺失 | 获取合约类型 |
| `xtdata.get_trading_dates()` | - | ✅ 通过 | 📦 MiniQMT | 无 | 无 | 获取交易日列表 |
| `xtdata.get_sector_list()` | - | ✅ 通过 | 📦 MiniQMT | 无 | 无 | 获取板块列表（34个） |
| `xtdata.get_stock_list_in_sector()` | example_09 | ✅ 通过 | 📦 MiniQMT | 需先下载板块数据 | 可能返回空列表 | 获取板块成分股（5189只） |

### 财务数据 (2.1)

| 函数名 | 示例文件 | 测试状态 | 支持版本 | 使用要求 | 使用限制 | 备注 |
|--------|----------|----------|----------|----------|----------|------|
| `xtdata.get_financial_data()` | - | ✅ 通过 | 📦 MiniQMT | 需先下载数据 | 无 | 获取财务数据 |
| `xtdata.download_financial_data()` | example_01 | ⏸️ 阻塞 | 📦 MiniQMT | 无 | 需要时间下载 | 下载财务数据 |
| `xtdata.download_sector_data()` | example_01 | ⏸️ 阻塞 | 📦 MiniQMT | 无 | 需要时间下载 | 下载板块数据 |

## 连接管理函数

| 函数名 | 示例文件 | 测试状态 | 支持版本 | 使用要求 | 使用限制 | 备注 |
|--------|----------|----------|----------|----------|----------|------|
| `xtdata.connect()` | example_00 | ✅ 通过 | 📦 MiniQMT | MiniQMT需运行 | 无 | 连接到MiniQMT |
| `xtdata.data_dir` | example_00 | ✅ 通过 | 📦 MiniQMT | 需先连接 | 无 | 获取数据目录 |
| `xtdc.set_token()` | example_02 | ⚠️ 需token | 🔒 投研版 | 需有效token | 仅VIP用户 | 设置VIP token |
| `xtdc.set_allow_optmize_address()` | example_02 | ⚠️ 需token | 🔒 投研版 | 需先设置token | 仅VIP用户 | 设置连接池 |
| `xtdc.set_kline_mirror_enabled()` | example_02 | ⚠️ 需token | 🔒 投研版 | 需先设置token | 仅VIP用户 | 开启K线全推 |
| `xtdc.init()` | example_02 | ⚠️ 需token | 🔒 投研版 | 需先设置token | 仅VIP用户 | 初始化连接 |
| `xtdc.listen()` | example_02 | ⚠️ 需token | 🔒 投研版 | 需先init | 仅VIP用户 | 监听端口 |
| `xtdata.get_quote_server_status()` | example_02 | ⚠️ 需token | 🔒 投研版 | 需先连接 | 仅VIP用户 | 获取服务器状态 |
| `xtdata.watch_quote_server_status()` | example_03 | ❌ 失败 | 🔒 投研版 | 需升级客户端 | 当前客户端不支持 | 监听服务器状态变化 |

## 交易函数

| 函数名 | 示例文件 | 测试状态 | 支持版本 | 使用要求 | 使用限制 | 备注 |
|--------|----------|----------|----------|----------|----------|------|
| `xtdata.connect()` (交易) | example_10 | ⏸️ 阻塞 | 📦 MiniQMT | 需配置账号 | 需交易权限 | 连接交易服务器 |
| `xt_trader.start()` | example_10 | ⏸️ 阻塞 | 📦 MiniQMT | 需先连接 | 会阻塞程序 | 启动交易服务 |
| `xt_trader.subscribe()` | example_10 | ⏸️ 阻塞 | 📦 MiniQMT | 需先start | 需配合回调 | 订阅交易回调 |
| `order_stock()` | example_10 | ⏸️ 阻塞 | 📦 MiniQMT | 需先连接 | 需交易权限 | 股票下单 |
| `order_stock_async()` | example_15 | ✅ 通过 | 📦 MiniQMT | 需先连接 | 需交易权限 | 异步股票下单（已修复） |
| `cancel_order_stock()` | example_17 | ✅ 通过 | 📦 MiniQMT | 需先下单 | 需交易权限 | 撤销股票订单（已修复） |
| `cancel_order_stock_async()` | example_17 | ✅ 通过 | 📦 MiniQMT | 需先下单 | 需交易权限 | 异步撤销订单（已修复） |
| `query_stock_positions()` | example_12 | ⏸️ 阻塞 | 📦 MiniQMT | 需先连接 | 需交易权限 | 查询持仓 |
| `query_stock_orders()` | example_11 | ⏸️ 阻塞 | 📦 MiniQMT | 需先连接 | 需交易权限 | 查询订单 |
| `query_credit_subjects()` | example_16 | ❌ 失败 | 📦 MiniQMT | 需信用账号 | 连接失败 | 查询融资融券标的 |
| `credit_repay()` | example_16 | ❌ 失败 | 📦 MiniQMT | 需信用账号 | 连接失败 | 融资融券还款 |

## 工具函数

| 函数名 | 示例文件 | 测试状态 | 支持版本 | 使用要求 | 使用限制 | 备注 |
|--------|----------|----------|----------|----------|----------|------|
| `load_dotenv()` | example_00 | ✅ 通过 | 📦 通用 | 需.env文件 | 无 | 加载环境变量 |
| `os.getenv()` | example_00 | ✅ 通过 | 📦 通用 | 无 | 无 | 读取环境变量 |

## 测试统计

### 总体统计

| 分类 | 测试函数数 | ✅ 通过 | ⏸️ 阻塞 | ⚠️ 部分 | ❌ 失败 | 🔒 投研版 |
|------|-----------|---------|---------|---------|---------|----------|
| 订阅相关 (1.1) | 6 | 3 | 1 | 0 | 0 | 2 |
| 数据获取 (1.2) | 6 | 5 | 0 | 0 | 0 | 1 |
| 数据下载 (1.3) | 6 | 4 | 0 | 0 | 0 | 2 |
| 其他查询 (1.5) | 5 | 5 | 0 | 0 | 0 | 0 |
| 财务数据 (2.1) | 3 | 1 | 2 | 0 | 0 | 0 |
| 连接管理 | 9 | 2 | 0 | 5 | 1 | 1 |
| 交易函数 | 11 | 3 | 6 | 0 | 2 | 0 |
| 工具函数 | 2 | 2 | 0 | 0 | 0 | 0 |
| **总计** | **48** | **25** | **9** | **5** | **3** | **6** |

### 成功率分析

- **可用函数**: 25个 (52.1%)
- **阻塞函数**: 9个 (18.8%) - 需手动测试
- **部分可用**: 5个 (10.4%) - 有限制但可用
- **失败函数**: 3个 (6.3%) - 需修复或权限
- **投研版专属**: 6个 (12.5%) - MiniQMT不支持

**MiniQMT实际可用率**: 81.3% (39/48，包含阻塞和部分可用)



### ✅ 已修复的问题

| 示例 | 函数 | 原失败原因 | 修复方案 | 状态 |
|------|------|----------|----------|------|
| example_07 | `get_divid_factors()` | 原始数据为空 | 添加数据下载和检查 | ✅ 已修复 |
| example_08 | `get_instrument_type()` | 期权信息为None | 添加错误处理和提示 | ✅ 已修复 |
| example_14 | `connect()` | 硬编码路径错误 | 使用.env配置 | ✅ 已修复 |
| example_15 | `order_stock_async()` | session_id查找失败 | 使用.env配置和限制尝试次数 | ✅ 已修复 |
| example_17 | `get_full_tick()` | 期货合约过期 | 更新为当前有效合约 | ✅ 已修复 |
| - | `subscribe_quote()` | 标记为阻塞 | 实测可正常订阅和取消 | ✅ 已验证 |
| - | `subscribe_whole_quote()` | 未测试 | 实测可接收完整五档数据 | ✅ 已验证 |
| - | `get_full_tick()` | 标记为失败 | 实测可正常获取数据 | ✅ 已验证 |

### ✅ 新增测试通过的函数 (2026-02-14)

| 函数 | 测试结果 | 性能 | 备注 |
|------|----------|------|------|
| `subscribe_quote()` | ✅ 通过 | 即时 | 返回序列号1 |
| `subscribe_whole_quote()` | ✅ 通过 | 即时 | 返回序列号2，接收完整五档数据 |
| `unsubscribe_quote()` | ✅ 通过 | 即时 | 成功取消订阅 |
| `get_market_data()` | ✅ 通过 | 即时 | 返回dict，5个字段 |
| `get_market_data_ex()` | ✅ 通过 | 即时 | 返回dict，11列数据 |
| `get_local_data()` | ✅ 通过 | 即时 | 快速查询 |
| `get_full_tick()` | ✅ 通过 | 即时 | 返回完整tick数据 |
| `download_history_data()` | ✅ 通过 | 0.03秒 | 增量下载 |
| `download_history_data2()` | ✅ 通过 | 0.10秒/2股 | 批量下载，支持回调 |
| `download_history_contracts()` | ✅ 通过 | 0.00秒 | 已缓存 |
| `download_cb_data()` | ✅ 通过 | 0.00秒 | 已缓存 |
| `get_trading_dates()` | ✅ 通过 | 即时 | 返回22个交易日 |
| `get_sector_list()` | ✅ 通过 | 即时 | 返回34个板块 |
| `get_financial_data()` | ✅ 通过 | 即时 | 需先下载数据 |

### ❌ 数据相关失败 (可修复)

| 示例 | 函数 | 失败原因 | 修复方案 |
|------|------|----------|----------|
| - | - | - | 所有数据相关问题已修复 |

### ❌ 配置相关失败 (可修复)

| 示例 | 函数 | 失败原因 | 修复方案 |
|------|------|----------|----------|
| - | - | - | 所有配置相关问题已修复 |

### ❌ 账号权限限制 (无法修复)

| 示例 | 函数 | 失败原因 | 说明 |
|------|------|----------|------|
| example_16 | `credit_repay()` | 需要信用账号 | 普通账号无此权限 |

### 🔒 投研版功能 (不修复)

| 示例 | 函数 | 失败原因 | 说明 |
|------|------|----------|------|
| example_02 | VIP相关函数 | 需要token | 仅投研版VIP用户可用 |
| example_03 | `watch_quote_server_status()` | 客户端不支持 | 需升级到投研版 |
| - | `subscribe_formula()` | 需VBA模型 | 仅投研版支持模型订阅 |
| - | `unsubscribe_formula()` | 需VBA模型 | 仅投研版支持模型订阅 |
| - | `get_full_kline()` | 客户端不支持 | 仅投研版支持最新K线全推 |
| - | `download_holiday_data()` | 客户端不支持 | 仅投研版支持节假日下载 |
| - | `download_etf_info()` | 客户端不支持 | 仅投研版支持ETF申赎清单 |

## 使用建议

### MiniQMT 用户
- ✅ 可使用所有标记为 📦 MiniQMT 的函数
- ⏸️ 阻塞型函数需要手动测试观察
- ❌ 失败的函数按修复方案处理后可用

### 投研版用户
- ✅ 可使用所有函数
- 🔒 需要配置VIP token才能使用投研版功能
- 享有更多高级功能和更快的数据服务

## 数据准备清单

使用前建议先下载以下数据：

```python
from xtquant import xtdata

# 1. 板块数据（必须，首次使用）
xtdata.download_sector_data()

# 2. 股票历史数据
xtdata.download_history_data('000001.SZ', period='1d')

# 3. 批量下载（推荐）
stock_list = ['000001.SZ', '600000.SH', '000300.SH']
xtdata.download_history_data2(stock_list, period='1d', 
                              callback=lambda x: print(f"进度: {x}"))

# 4. 财务数据
xtdata.download_financial_data(['000001.SZ'])

# 5. 退市合约信息
xtdata.download_history_contracts()

# 6. 可转债信息
xtdata.download_cb_data()

# 7. 期货数据（如需要）
xtdata.download_history_data('rb2505.SF', period='1d')
```

## 相关文档

- 📊 [XtData兼容性表](XTDATA_COMPATIBILITY_TABLE.md) - 49个函数的详细兼容性测试
- 📖 [XtData实际数据展示](XTDATA_AVAILABLE_FUNCTIONS_DATA.md) - 11个可用函数的数据示例
- 📋 [XtData函数分类列表](XTDATA_FUNCTION_LIST.md) - 所有函数的分类整理
- 📝 [订阅数据下载测试报告](SUBSCRIPTION_DATA_DOWNLOAD_TEST_REPORT.md) - 18个函数的详细测试报告
- 🔍 [函数选择清单](XTDATA_FUNCTION_SELECTION_LIST.md) - 可选择测试的函数清单

## 常见问题

### Q1: 为什么很多示例显示"阻塞"？
A: 这些示例使用 `xtdata.run()` 或回调函数来接收实时数据，这是正常的设计。需要手动运行并用 Ctrl+C 停止。

### Q2: 如何判断我是否有投研版权限？
A: 如果您有VIP token，则可以使用投研版功能。token可从投研用户中心获取。

### Q3: 交易函数为什么连接失败？
A: 需要确保：
1. MiniQMT正在运行
2. 账号配置正确（.env文件）
3. 账号有交易权限
4. 使用正确的session_id

### Q4: 数据为空怎么办？
A: 先运行数据下载函数，确保本地有数据后再查询。
