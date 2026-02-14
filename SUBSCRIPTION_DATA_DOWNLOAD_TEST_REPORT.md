# XtData 订阅、数据获取、数据下载函数测试报告

测试日期: 2026-02-14  
Python版本: 3.13  
xtquant版本: 250516.1.1  
MiniQMT版本: sp3 v1.0

---

## 📊 测试概览

| 分类 | 测试函数数 | ✅ 可用 | ❌ 不支持 | ⏭️ 跳过 |
|------|-----------|---------|----------|---------|
| 1.1 订阅相关 | 6 | 3 | 0 | 3 |
| 1.2 数据获取 | 6 | 5 | 1 | 0 |
| 1.3 数据下载 | 6 | 4 | 2 | 0 |
| **总计** | **18** | **12** | **3** | **3** |

**成功率**: 66.7% (12/18)  
**可测试成功率**: 80.0% (12/15，排除3个跳过的)

---

## 1.1 订阅相关 (6个函数)

### ✅ 可用函数 (3个)

#### 1. subscribe_quote() - 订阅单股行情

**测试结果**: ✅ 可用

**测试代码**:
```python
def callback(data):
    print(f"收到数据: {data}")

seq = xtdata.subscribe_quote('000001.SZ', period='1d', callback=callback)
# 返回序列号: 1
```

**返回值**: int (订阅序列号)

**功能说明**:
- 成功订阅单只股票的行情数据
- 返回订阅序列号，用于后续取消订阅
- 需要配合回调函数使用
- 需要调用 `run()` 才能接收实时数据

**使用场景**:
- 实时监控单只股票行情
- 策略中订阅特定股票
- 配合回调函数处理实时数据

---

#### 2. subscribe_whole_quote() - 订阅全推行情

**测试结果**: ✅ 可用

**测试代码**:
```python
def callback_whole(data):
    print(f"收到全推数据: {data}")

codes = ['000001.SZ']
seq = xtdata.subscribe_whole_quote(codes, callback=callback_whole)
# 返回序列号: 2
```

**返回值**: int (订阅序列号)

**实际接收数据示例**:
```python
{
    '000001.SZ': {
        'time': 1770966000000,
        'lastPrice': 10.91,
        'open': 10.96,
        'high': 10.99,
        'low': 10.9,
        'lastClose': 10.96,
        'amount': 607501400.0,
        'volume': 555047,
        'askPrice': [10.92, 10.93, 10.94, 10.95, 10.96],
        'bidPrice': [10.91, 10.9, 10.89, 10.88, 10.87],
        'askVol': [5853, 5023, 2773, 3410, 4981],
        'bidVol': [355, 24237, 3493, 5294, 1166],
        # ... 更多字段
    }
}
```

**功能说明**:
- 订阅完整的实时行情数据（包含五档买卖盘）
- 数据更新频率更高，信息更全面
- 取消订阅后仍会收到一次最后的数据推送

**使用场景**:
- 需要五档买卖盘数据
- 高频交易策略
- 实时行情显示

---

#### 3. unsubscribe_quote() - 反订阅行情数据

**测试结果**: ✅ 可用

**测试代码**:
```python
seq = xtdata.subscribe_quote('000001.SZ', period='1d', callback=callback)
xtdata.unsubscribe_quote(seq)  # 取消订阅
```

**功能说明**:
- 使用订阅序列号取消订阅
- 立即生效
- 可以取消 `subscribe_quote()` 和 `subscribe_whole_quote()` 的订阅

**使用场景**:
- 策略停止时取消订阅
- 动态调整监控股票列表
- 释放资源

---

### ⏭️ 跳过测试 (3个)

#### 4. run() - 阻塞线程接收行情回调

**测试结果**: ⏭️ 跳过（会永久阻塞程序）

**功能说明**:
- 阻塞当前线程，持续接收行情回调
- 必须在订阅后调用才能接收实时数据
- 程序会一直运行，直到手动停止

**使用示例**:
```python
# 订阅行情
xtdata.subscribe_quote('000001.SZ', period='1d', callback=callback)

# 阻塞接收数据（程序会一直运行）
xtdata.run()
```

**使用场景**:
- 实时行情监控程序
- 需要持续运行的策略
- 服务端程序

---

#### 5. subscribe_formula() - 订阅模型（投研版）

**测试结果**: ⏭️ 跳过（投研版专属功能）

**功能说明**:
- 订阅VBA模型的计算结果
- 仅投研版支持
- MiniQMT不可用

---

#### 6. unsubscribe_formula() - 反订阅模型（投研版）

**测试结果**: ⏭️ 跳过（投研版专属功能）

**功能说明**:
- 取消VBA模型订阅
- 仅投研版支持
- MiniQMT不可用

---

## 1.2 数据获取 (6个函数)

### ✅ 可用函数 (5个)

#### 7. get_market_data() - 获取行情数据

**测试结果**: ✅ 可用

**测试代码**:
```python
data = xtdata.get_market_data(['close'], ['000001.SZ'], period='1d', count=5)
```

**返回结构**: dict，键为字段名，值为DataFrame

**功能说明**:
- 核心行情数据获取接口
- 支持多字段、多股票、多周期
- 返回格式适合字段分析

**详细数据示例**: 参见 [XTDATA_AVAILABLE_FUNCTIONS_DATA.md](XTDATA_AVAILABLE_FUNCTIONS_DATA.md#1-get_market_data---获取行情数据)

---

#### 8. get_market_data_ex() - 获取扩展行情数据

**测试结果**: ✅ 可用

**测试代码**:
```python
data = xtdata.get_market_data_ex([], ['000001.SZ'], period='1d', count=5)
```

**返回结构**: dict，键为股票代码，值为DataFrame (5行 × 11列)

**功能说明**:
- 扩展版行情接口
- 返回格式适合时间序列分析
- 空列表返回所有字段

**详细数据示例**: 参见 [XTDATA_AVAILABLE_FUNCTIONS_DATA.md](XTDATA_AVAILABLE_FUNCTIONS_DATA.md#2-get_market_data_ex---获取扩展行情数据)

---

#### 9. get_local_data() - 获取本地行情数据

**测试结果**: ✅ 可用

**测试代码**:
```python
data = xtdata.get_local_data(['close'], ['000001.SZ'], period='1d', count=5)
```

**返回结构**: dict，键为股票代码，值为DataFrame

**功能说明**:
- 从本地缓存快速获取数据
- 速度比 `get_market_data()` 更快
- 适合频繁查询

**详细数据示例**: 参见 [XTDATA_AVAILABLE_FUNCTIONS_DATA.md](XTDATA_AVAILABLE_FUNCTIONS_DATA.md#3-get_local_data---获取本地行情数据)

---

#### 10. get_full_tick() - 获取全推数据

**测试结果**: ✅ 可用

**测试代码**:
```python
data = xtdata.get_full_tick(['000001.SZ'])
```

**返回结构**: dict，键为股票代码，值为dict（完整tick数据）

**功能说明**:
- 获取最新的实时行情快照
- 包含五档买卖盘
- 数据最全面

**详细数据示例**: 参见 [XTDATA_AVAILABLE_FUNCTIONS_DATA.md](XTDATA_AVAILABLE_FUNCTIONS_DATA.md#4-get_full_tick---获取全推数据)

---

#### 11. get_divid_factors() - 获取除权数据

**测试结果**: ✅ 可用

**测试代码**:
```python
data = xtdata.get_divid_factors('000001.SZ')
```

**返回结构**: DataFrame (28行 × 8列)

**功能说明**:
- 获取历史除权除息记录
- 用于复权计算
- 平安银行有28条除权记录

**详细数据示例**: 参见 [XTDATA_AVAILABLE_FUNCTIONS_DATA.md](XTDATA_AVAILABLE_FUNCTIONS_DATA.md#5-get_divid_factors---获取除权数据)

---

### ❌ 不支持函数 (1个)

#### 12. get_full_kline() - 获取最新交易日k线数据

**测试结果**: ❌ 投研版专属

**错误信息**:
```
当前客户端未支持此功能，请更新客户端或升级投研版
func:commonControl, error:{ "error" : { "ErrorID" : 300000, "ErrorMsg" : "function not realize" } }
```

**功能说明**:
- 获取最新交易日的完整K线数据
- 仅投研版支持
- MiniQMT不可用

**替代方案**:
使用 `get_market_data()` 或 `get_market_data_ex()` 获取最新数据

---

## 1.3 数据下载 (6个函数)

### ✅ 可用函数 (4个)

#### 13. download_history_data() - 下载历史行情数据

**测试结果**: ✅ 可用

**测试代码**:
```python
xtdata.download_history_data('000001.SZ', period='1d', start_time='', end_time='', incrementally=True)
```

**性能**: 耗时 0.03秒（增量下载）

**功能说明**:
- 下载单只股票的历史行情数据
- 支持增量下载（incrementally=True）
- 会阻塞程序直到下载完成

**参数说明**:
- `stock_code`: 股票代码
- `period`: 周期（'1d', '1m', '5m'等）
- `start_time`: 开始时间（空字符串表示从最早）
- `end_time`: 结束时间（空字符串表示到最新）
- `incrementally`: 是否增量下载

**使用场景**:
- 首次使用前下载历史数据
- 定期更新数据
- 补充缺失数据

---

#### 14. download_history_data2() - 下载历史行情数据（批量版）

**测试结果**: ✅ 可用

**测试代码**:
```python
def callback(data):
    print(f"进度: {data}")

stock_list = ['000001.SZ', '600000.SH']
xtdata.download_history_data2(stock_list, period='1d', callback=callback)
```

**性能**: 耗时 0.10秒（2只股票）

**进度回调数据**:
```python
{'finished': 1, 'total': 2, 'stockcode': '', 'message': '600000.SH'}
{'finished': 2, 'total': 2, 'stockcode': '', 'message': '000001.SZ'}
```

**功能说明**:
- 批量下载多只股票的历史数据
- 支持进度回调
- 比逐个下载更高效

**使用场景**:
- 批量下载全市场数据
- 需要显示下载进度
- 大规模数据准备

---

#### 15. download_history_contracts() - 下载过期（退市）合约信息

**测试结果**: ✅ 可用

**测试代码**:
```python
xtdata.download_history_contracts()
```

**性能**: 耗时 0.00秒（数据已存在）

**功能说明**:
- 下载已退市的股票和过期的期货合约信息
- 用于历史数据分析
- 避免查询退市股票时出错

**使用场景**:
- 历史回测需要退市股票数据
- 期货合约历史分析
- 完整的市场数据库

---

#### 17. download_cb_data() - 可转债基础信息下载

**测试结果**: ✅ 可用

**测试代码**:
```python
xtdata.download_cb_data()
```

**性能**: 耗时 0.00秒（数据已存在）

**功能说明**:
- 下载可转债的基础信息
- 包含转股价、到期日等信息
- 需要配合 `get_cb_info()` 使用

**使用场景**:
- 可转债策略
- 可转债数据分析
- 转股套利

---

### ❌ 不支持函数 (2个)

#### 16. download_holiday_data() - 节假日下载

**测试结果**: ❌ 投研版专属

**错误信息**:
```
当前客户端未支持此功能，请更新客户端或升级投研版
func:commonControl, error:{ "error" : { "ErrorID" : 300000, "ErrorMsg" : "function not realize" } }
```

**功能说明**:
- 下载节假日数据
- 仅投研版支持
- MiniQMT不可用

**替代方案**:
使用 `get_trading_dates()` 获取交易日列表，反推节假日

---

#### 18. download_etf_info() - ETF申赎清单信息下载

**测试结果**: ❌ 投研版专属

**错误信息**:
```
当前客户端未支持此功能，请更新客户端或升级投研版
func:commonControl, error:{ "error" : { "ErrorID" : 300000, "ErrorMsg" : "function not realize" } }
```

**功能说明**:
- 下载ETF申赎清单信息
- 仅投研版支持
- MiniQMT不可用

**替代方案**:
从其他数据源获取ETF申赎清单

---

## 📈 测试结果分析

### 1. 订阅功能完全可用

MiniQMT的订阅功能完全正常：
- ✅ `subscribe_quote()` - 单股订阅
- ✅ `subscribe_whole_quote()` - 全推订阅
- ✅ `unsubscribe_quote()` - 取消订阅

**注意事项**:
- 订阅后需要调用 `run()` 才能接收实时数据
- `run()` 会永久阻塞程序
- 取消订阅后可能还会收到最后一次数据推送

### 2. 数据获取功能强大

5个核心数据获取函数全部可用：
- ✅ `get_market_data()` - 主要接口
- ✅ `get_market_data_ex()` - 扩展接口
- ✅ `get_local_data()` - 快速查询
- ✅ `get_full_tick()` - 实时快照
- ✅ `get_divid_factors()` - 除权数据

**唯一不可用**:
- ❌ `get_full_kline()` - 投研版专属

### 3. 数据下载功能部分可用

4个下载函数可用，2个不可用：

**可用**:
- ✅ `download_history_data()` - 单股下载
- ✅ `download_history_data2()` - 批量下载
- ✅ `download_history_contracts()` - 退市合约
- ✅ `download_cb_data()` - 可转债信息

**不可用**:
- ❌ `download_holiday_data()` - 投研版专属
- ❌ `download_etf_info()` - 投研版专属

### 4. 性能表现优秀

所有下载函数都非常快速：
- 单股下载: 0.03秒
- 批量下载(2只): 0.10秒
- 退市合约: 0.00秒（已缓存）
- 可转债: 0.00秒（已缓存）

---

## 💡 使用建议

### 1. 实时行情监控

```python
from xtquant import xtdata

def on_data(data):
    for stock, tick in data.items():
        print(f"{stock}: {tick['lastPrice']}")

# 订阅全推行情
seq = xtdata.subscribe_whole_quote(['000001.SZ', '600000.SH'], callback=on_data)

# 阻塞接收数据
xtdata.run()
```

### 2. 历史数据准备

```python
from xtquant import xtdata

# 批量下载历史数据
def on_progress(data):
    print(f"进度: {data['finished']}/{data['total']}")

# 获取全市场股票
all_stocks = xtdata.get_stock_list_in_sector("沪深A股")

# 批量下载（建议分批，每批100只）
batch_size = 100
for i in range(0, len(all_stocks), batch_size):
    batch = all_stocks[i:i+batch_size]
    xtdata.download_history_data2(batch, period='1d', callback=on_progress)
    print(f"完成第 {i//batch_size + 1} 批")
```

### 3. 快速数据查询

```python
from xtquant import xtdata

# 使用 get_local_data 快速查询
stocks = ['000001.SZ', '600000.SH', '000300.SH']
data = xtdata.get_local_data(['close', 'volume'], stocks, period='1d', count=10)

for stock, df in data.items():
    print(f"\n{stock}:")
    print(df.tail())
```

---

## 🔍 常见问题

### Q1: 订阅后为什么收不到数据？

A: 需要调用 `xtdata.run()` 阻塞接收数据。注意 `run()` 会永久阻塞程序。

### Q2: 下载函数会阻塞多久？

A: 根据测试，下载速度很快：
- 单股: 0.03秒
- 批量(2只): 0.10秒
- 估算: 100只股票约5秒

### Q3: 如何获取节假日数据？

A: MiniQMT不支持 `download_holiday_data()`，替代方案：
- 使用 `get_trading_dates()` 获取交易日
- 反推非交易日即为节假日

### Q4: 订阅和数据获取有什么区别？

A:
- **订阅**: 实时推送，需要回调函数，适合实时监控
- **数据获取**: 主动查询，返回历史数据，适合分析和回测

---

## 📊 完整测试数据

详细的测试结果已保存到: `test_subscription_data_download_results.json`

---

**报告版本**: 1.0  
**测试完成日期**: 2026-02-14  
**测试函数数**: 18个  
**可用函数数**: 12个 (66.7%)  
**文档作者**: Kiro AI Assistant
