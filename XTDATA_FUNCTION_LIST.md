# XtData 行情模块函数分类列表

文档来源: `docs/XtQuant_XtData行情模块文档.md`  
整理日期: 2026-02-14

---

## 一、行情接口 (3.1)

### 1.1 订阅相关

| 序号 | 函数名 | 功能说明 | 是否阻塞 |
|------|--------|----------|----------|
| 1 | `subscribe_quote()` | 订阅单股行情 | 否 |
| 2 | `subscribe_whole_quote()` | 订阅全推行情 | 否 |
| 3 | `unsubscribe_quote()` | 反订阅行情数据 | 否 |
| 4 | `run()` | 阻塞线程接收行情回调 | 是 |
| 5 | `subscribe_formula()` | 订阅模型（投研版） | 否 |
| 6 | `unsubscribe_formula()` | 反订阅模型（投研版） | 否 |

### 1.2 数据获取

| 序号 | 函数名 | 功能说明 | 是否阻塞 |
|------|--------|----------|----------|
| 7 | `get_market_data()` | 获取行情数据（主要接口） | 否 |
| 8 | `get_market_data_ex()` | 获取行情数据（扩展版本） | 否 |
| 9 | `get_local_data()` | 获取本地行情数据 | 否 |
| 10 | `get_full_tick()` | 获取全推数据 | 否 |
| 11 | `get_divid_factors()` | 获取除权数据 | 否 |
| 12 | `get_full_kline()` | 获取最新交易日k线数据 | 否 |

### 1.3 数据下载

| 序号 | 函数名 | 功能说明 | 是否阻塞 |
|------|--------|----------|----------|
| 13 | `download_history_data()` | 下载历史行情数据 | 是 |
| 14 | `download_history_data2()` | 下载历史行情数据（批量版） | 是 |
| 15 | `download_history_contracts()` | 下载过期（退市）合约信息 | 是 |
| 16 | `download_holiday_data()` | 节假日下载 | 是 |
| 17 | `download_cb_data()` | 可转债基础信息下载 | 是 |
| 18 | `download_etf_info()` | ETF申赎清单信息下载 | 是 |

### 1.4 模型相关（投研版）

| 序号 | 函数名 | 功能说明 | 是否阻塞 |
|------|--------|----------|----------|
| 19 | `call_formula()` | 调用模型 | 否 |
| 20 | `call_formula_batch()` | 批量调用模型 | 否 |
| 21 | `generate_index_data()` | 生成因子数据 | 否 |

### 1.5 其他查询

| 序号 | 函数名 | 功能说明 | 是否阻塞 |
|------|--------|----------|----------|
| 22 | `get_holidays()` | 获取节假日数据 | 否 |
| 23 | `get_trading_calendar()` | 获取交易日历 | 否 |
| 24 | `get_cb_info()` | 获取可转债基础信息 | 否 |
| 25 | `get_ipo_info()` | 获取新股申购信息 | 否 |
| 26 | `get_period_list()` | 获取可用周期列表 | 否 |
| 27 | `get_etf_info()` | ETF申赎清单信息获取 | 否 |

---

## 二、财务数据接口 (3.2)

### 2.1 财务数据

| 序号 | 函数名 | 功能说明 | 是否阻塞 |
|------|--------|----------|----------|
| 28 | `get_financial_data()` | 获取财务数据 | 否 |
| 29 | `download_financial_data()` | 下载财务数据 | 是 |
| 30 | `download_financial_data2()` | 下载财务数据（批量版） | 是 |

---

## 三、基础行情信息 (3.3)

### 3.1 合约信息

| 序号 | 函数名 | 功能说明 | 是否阻塞 |
|------|--------|----------|----------|
| 31 | `get_instrument_detail()` | 获取合约基础信息 | 否 |
| 32 | `get_instrument_type()` | 获取合约类型 | 否 |
| 33 | `get_trading_dates()` | 获取交易日列表 | 否 |

### 3.2 板块管理

| 序号 | 函数名 | 功能说明 | 是否阻塞 |
|------|--------|----------|----------|
| 34 | `get_sector_list()` | 获取板块列表 | 否 |
| 35 | `get_stock_list_in_sector()` | 获取板块成分股列表 | 否 |
| 36 | `download_sector_data()` | 下载板块分类信息 | 是 |
| 37 | `create_sector_folder()` | 创建板块目录节点 | 否 |
| 38 | `create_sector()` | 创建板块 | 否 |
| 39 | `add_sector()` | 添加自定义板块 | 否 |
| 40 | `remove_stock_from_sector()` | 移除板块成分股 | 否 |
| 41 | `remove_sector()` | 移除自定义板块 | 否 |
| 42 | `reset_sector()` | 重置板块 | 否 |

### 3.3 指数相关

| 序号 | 函数名 | 功能说明 | 是否阻塞 |
|------|--------|----------|----------|
| 43 | `get_index_weight()` | 获取指数成分权重信息 | 否 |
| 44 | `download_index_weight()` | 下载指数成分权重信息 | 是 |

---

## 四、Level-2 行情接口（未在文档中单独列出，但在字段说明中提到）

### 4.1 Level-2 数据获取

| 序号 | 函数名 | 功能说明 | 是否阻塞 |
|------|--------|----------|----------|
| 45 | `get_l2_quote()` | 获取Level-2实时行情快照 | 否 |
| 46 | `get_l2_order()` | 获取Level-2逐笔委托 | 否 |
| 47 | `get_l2_transaction()` | 获取Level-2逐笔成交 | 否 |
| 48 | `get_l2_quote_aux()` | 获取Level-2实时行情补充 | 否 |
| 49 | `get_l2_order_queue()` | 获取Level-2委买委卖一档委托队列 | 否 |

---

## 统计信息

### 按功能分类

| 一级分类 | 二级分类 | 函数数量 |
|---------|---------|---------|
| 一、行情接口 | 1.1 订阅相关 | 6 |
| 一、行情接口 | 1.2 数据获取 | 6 |
| 一、行情接口 | 1.3 数据下载 | 6 |
| 一、行情接口 | 1.4 模型相关 | 3 |
| 一、行情接口 | 1.5 其他查询 | 6 |
| 二、财务数据接口 | 2.1 财务数据 | 3 |
| 三、基础行情信息 | 3.1 合约信息 | 3 |
| 三、基础行情信息 | 3.2 板块管理 | 9 |
| 三、基础行情信息 | 3.3 指数相关 | 2 |
| 四、Level-2行情 | 4.1 Level-2数据 | 5 |
| **总计** | **10个二级分类** | **49个函数** |

### 按是否阻塞分类

| 类型 | 数量 | 百分比 |
|------|------|--------|
| 非阻塞函数 | 40 | 81.6% |
| 阻塞函数 | 9 | 18.4% |
| **总计** | **49** | **100%** |

### 按版本要求分类

| 版本要求 | 函数数量 | 说明 |
|---------|---------|------|
| MiniQMT + 投研版 | 46 | 通用函数 |
| 仅投研版 | 3 | 模型相关函数 |
| **总计** | **49** | - |

---

## 重要说明

### 阻塞函数列表

以下函数会阻塞程序执行，直到操作完成：

1. `run()` - 永久阻塞，用于维持程序运行
2. `download_history_data()` - 下载完成后返回
3. `download_history_data2()` - 下载完成后返回
4. `download_history_contracts()` - 下载完成后返回
5. `download_holiday_data()` - 下载完成后返回
6. `download_cb_data()` - 下载完成后返回
7. `download_etf_info()` - 下载完成后返回
8. `download_financial_data()` - 下载完成后返回
9. `download_financial_data2()` - 下载完成后返回
10. `download_sector_data()` - 下载完成后返回
11. `download_index_weight()` - 下载完成后返回

### 投研版专属函数

以下函数需要连接投研版才能使用：

1. `subscribe_formula()` - 订阅VBA模型
2. `unsubscribe_formula()` - 反订阅VBA模型
3. `call_formula()` - 调用VBA模型
4. `call_formula_batch()` - 批量调用VBA模型
5. `generate_index_data()` - 生成因子数据

### Level-2 行情函数

以下函数需要Level-2行情权限：

1. `get_l2_quote()` - Level-2实时行情快照
2. `get_l2_order()` - Level-2逐笔委托
3. `get_l2_transaction()` - Level-2逐笔成交
4. `get_l2_quote_aux()` - Level-2实时行情补充
5. `get_l2_order_queue()` - Level-2委买委卖队列

---

## 使用建议

### 1. 数据准备流程

```python
# 1. 下载板块数据（首次使用或定期更新）
xtdata.download_sector_data()

# 2. 下载历史行情数据
xtdata.download_history_data('000001.SZ', period='1d')

# 3. 下载财务数据
xtdata.download_financial_data(['000001.SZ'])

# 4. 获取数据
data = xtdata.get_market_data(['close'], ['000001.SZ'], period='1d')
```

### 2. 实时行情订阅流程

```python
# 1. 定义回调函数
def on_data(datas):
    for stock_code in datas:
        print(stock_code, datas[stock_code])

# 2. 订阅行情
seq = xtdata.subscribe_quote('000001.SZ', period='1d', callback=on_data)

# 3. 保持程序运行
xtdata.run()
```

### 3. 批量数据下载

```python
# 使用批量版本，支持进度回调
def on_progress(data):
    print(f"进度: {data['finished']}/{data['total']}")

stock_list = ['000001.SZ', '600000.SH', '000300.SH']
xtdata.download_history_data2(stock_list, period='1d', callback=on_progress)
```

---

## 测试建议

### 优先测试的核心函数（20个）

#### 高优先级（必测）

1. `get_market_data()` - 核心数据获取接口
2. `get_market_data_ex()` - 扩展数据获取接口
3. `get_instrument_detail()` - 合约信息查询
4. `get_instrument_type()` - 合约类型查询
5. `get_trading_dates()` - 交易日列表
6. `get_sector_list()` - 板块列表
7. `get_stock_list_in_sector()` - 板块成分股
8. `get_full_tick()` - 全推数据
9. `get_divid_factors()` - 除权数据
10. `get_financial_data()` - 财务数据

#### 中优先级（建议测试）

11. `get_trading_calendar()` - 交易日历
12. `get_holidays()` - 节假日数据
13. `get_index_weight()` - 指数权重
14. `get_cb_info()` - 可转债信息
15. `get_ipo_info()` - 新股申购信息
16. `get_period_list()` - 可用周期列表
17. `get_etf_info()` - ETF申赎清单
18. `get_local_data()` - 本地数据获取
19. `get_full_kline()` - 最新交易日K线
20. `subscribe_quote()` - 订阅行情（需要特殊测试）

#### 低优先级（可选测试）

- 板块管理函数（create_sector, add_sector等）
- Level-2行情函数（需要特殊权限）
- 投研版专属函数（需要投研版环境）

---

**整理完成日期**: 2026-02-14  
**函数总数**: 49个  
**文档来源**: XtQuant官方文档
