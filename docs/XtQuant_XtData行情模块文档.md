# XtQuant.XtData 行情模块文档

**原始文档URL**: 
https://dict.thinktrader.net/nativeApi/xtdata.html

**文档说明**: 
xtdata是xtquant库中提供行情相关数据的模块，本模块旨在提供精简直接的数据满足量化交易者的数据需求，作为python库的形式可以被灵活添加到各种策略脚本中。主要提供行情数据（历史和实时的K线和分笔）、财务数据、合约基础信息、板块和行业分类信息等通用的行情数据。

---

## 目录

### [1. 版本信息](#1-版本信息-1)
### [2. 接口概述](#2-接口概述-1)
- [2.1 运行逻辑](#21-运行逻辑)
- [2.2 接口分类](#22-接口分类)
- [2.3 常用类型说明](#23-常用类型说明)
- [2.4 请求限制](#24-请求限制)

### [3. 接口说明](#3-接口说明-1)
- [3.1 行情接口](#31-行情接口)
  - [3.1.1 订阅单股行情](#311-订阅单股行情)
  - [3.1.2 订阅全推行情](#312-订阅全推行情)
  - [3.1.3 反订阅行情数据](#313-反订阅行情数据)
  - [3.1.4 阻塞线程接收行情回调](#314-阻塞线程接收行情回调)
  - [3.1.5 订阅模型](#315-订阅模型)
  - [3.1.6 反订阅模型](#316-反订阅模型)
  - [3.1.7 调用模型](#317-调用模型)
  - [3.1.8 批量调用模型](#318-批量调用模型)
  - [3.1.9 生成因子数据](#319-生成因子数据)
  - [3.1.10 获取行情数据](#3110-获取行情数据)
  - [3.1.11 获取本地行情数据](#3111-获取本地行情数据)
  - [3.1.12 获取全推数据](#3112-获取全推数据)
  - [3.1.13 获取除权数据](#3113-获取除权数据)
  - [3.1.14 下载历史行情数据](#3114-下载历史行情数据)
  - [3.1.15 下载过期（退市）合约信息](#3115-下载过期退市合约信息)
  - [3.1.16 获取节假日数据](#3116-获取节假日数据)
  - [3.1.17 获取交易日历](#3117-获取交易日历)
  - [3.1.18 可转债基础信息的下载](#3118-可转债基础信息的下载)
  - [3.1.19 获取可转债基础信息](#3119-获取可转债基础信息)
  - [3.1.20 获取新股申购信息](#3120-获取新股申购信息)
  - [3.1.21 获取可用周期列表](#3121-获取可用周期列表)
  - [3.1.22 ETF申赎清单信息下载](#3122-etf申赎清单信息下载)
  - [3.1.23 ETF申赎清单信息获取](#3123-etf申赎清单信息获取)
  - [3.1.24 节假日下载](#3124-节假日下载)
  - [3.1.25 获取最新交易日k线数据](#3125-获取最新交易日k线数据)
- [3.2 财务数据接口](#32-财务数据接口)
  - [3.2.1 获取财务数据](#321-获取财务数据)
  - [3.2.2 下载财务数据](#322-下载财务数据)
- [3.3 基础行情信息](#33-基础行情信息)
  - [3.3.1 获取合约基础信息](#331-获取合约基础信息)
  - [3.3.2 获取合约类型](#332-获取合约类型)
  - [3.3.3 获取交易日列表](#333-获取交易日列表)
  - [3.3.4 获取板块列表](#334-获取板块列表)
  - [3.3.5 获取板块成分股列表](#335-获取板块成分股列表)
  - [3.3.6 下载板块分类信息](#336-下载板块分类信息)
  - [3.3.7 创建板块目录节点](#337-创建板块目录节点)
  - [3.3.8 创建板块](#338-创建板块)
  - [3.3.9 添加自定义板块](#339-添加自定义板块)
  - [3.3.10 移除板块成分股](#3310-移除板块成分股)
  - [3.3.11 移除自定义板块](#3311-移除自定义板块)
  - [3.3.12 重置板块](#3312-重置板块)
  - [3.3.13 获取指数成分权重信息](#3313-获取指数成分权重信息)
  - [3.3.14 下载指数成分权重信息](#3314-下载指数成分权重信息)

### [4. 附录](#4-附录-1)
- [4.1 行情数据字段列表](#41-行情数据字段列表)
  - [4.1.1 tick - 分笔数据](#411-tick---分笔数据)
  - [4.1.2 1m / 5m / 1d - K线数据](#412-1m--5m--1d---k线数据)
  - [4.1.3 除权数据](#413-除权数据)
  - [4.1.4 l2quote - level2实时行情快照](#414-l2quote---level2实时行情快照)
  - [4.1.5 l2order - level2逐笔委托](#415-l2order---level2逐笔委托)
  - [4.1.6 l2transaction - level2逐笔成交](#416-l2transaction---level2逐笔成交)
  - [4.1.7 l2quoteaux - level2实时行情补充](#417-l2quoteaux---level2实时行情补充总买总卖)
  - [4.1.8 l2orderqueue - level2委买委卖一档委托队列](#418-l2orderqueue---level2委买委卖一档委托队列)
- [4.2 数据字典](#42-数据字典)
  - [4.2.1 证券状态](#421-证券状态)
  - [4.2.2 委托类型](#422-委托类型)
  - [4.2.3 委托方向](#423-委托方向)
  - [4.2.4 成交标志](#424-成交标志)
  - [4.2.5 现金替代标志](#425-现金替代标志)
- [4.3 财务数据字段列表](#43-财务数据字段列表)
  - [4.3.1 Balance - 资产负债表](#431-balance---资产负债表)
  - [4.3.2 Income - 利润表](#432-income---利润表)
  - [4.3.3 CashFlow - 现金流量表](#433-cashflow---现金流量表)
  - [4.3.4 PershareIndex - 主要指标](#434-pershareindex---主要指标)
  - [4.3.5 Capital - 股本表](#435-capital---股本表)
  - [4.3.6 Top10holder/Top10flowholder - 十大股东/十大流通股东](#436-top10holdertop10flowholder---十大股东十大流通股东)
  - [4.3.7 Holdernum - 股东数](#437-holdernum---股东数)
- [4.4 合约信息字段列表](#44-合约信息字段列表)
- [4.5 代码示例](#45-代码示例)
  - [4.5.1 时间戳转换](#451-时间戳转换)

---

## 1. 版本信息

### 主要版本更新记录

**2020-09-01**: 初稿

**2020-09-07**: 
- 添加获取除权数据的接口`get_divid_factors`
- 获取合约信息、获取合约类型接口完善
- 获取交易日列表接口`get_trading_dates`支持指定日期范围

**2020-09-13**: 
- 添加财务数据接口
- 将`volumn`拼写错误修正为`volume`

**2020-11-23**: 
- 合约基础信息`CreateDate` `OpenDate`字段类型由`int`调整为`str`

**2021-07-20**: 
- 添加新版下载数据接口`download_history_data2`和`download_financial_data2`

**2022-06-27**: 
- K线添加前收价、停牌标记字段

**2022-09-30**: 
- 添加交易日历相关接口

**2023-01-04**: 
- 添加千档行情获取

**2023-01-31**: 
- 可转债基础信息的下载和获取

**2023-02-06**: 
- 添加连接到指定ip端口的接口`reconnect`

**2023-02-07**: 
- 支持QMT的本地Python模式

**2023-08-21**: 
- 数据接口支持投研版特色数据

**2023-11-27**: 
- ETF申赎清单信息下载和获取

**2024-01-19**: 
- 支持获取期货历史主力合约数据
- 支持获取日线以上周期的K线数据

**2024-05-15**: 
- 获取最新交易日k线数据`get_full_kline`

---

## 2. 接口概述

### 2.1 运行逻辑

xtdata提供和MiniQmt的交互接口，本质是和MiniQmt建立连接，由MiniQmt处理行情数据请求，再把结果回传返回到python层。使用的行情服务器以及能获取到的行情数据和MiniQmt是一致的。

对于数据获取接口，使用时需要先确保MiniQmt已有所需要的数据，如果不足可以通过补充数据接口补充，再调用数据获取接口获取。

对于订阅接口，直接设置数据回调，数据到来时会由回调返回。订阅接收到的数据一般会保存下来，同种数据不需要再单独补充。

### 2.2 接口分类

#### 行情数据接口
- **subscribe_ / unsubscribe_**: 订阅/反订阅
- **get_**: 获取数据
- **download_**: 下载数据

#### 常见用法
- level1数据的历史部分用`download_history_data`补充，实时部分用`subscribe_XXX`订阅，使用`get_XXX`获取
- level2数据实时部分用`subscribe_XXX`订阅，用`get_l2_XXX`获取。level2函数无历史数据存储，跨交易日后数据清理

#### 其他接口
- 财务数据
- 合约基础信息
- 基础行情数据板块分类信息等基础信息

### 2.3 常用类型说明

#### stock_code - 合约代码
格式为 `code.market`，例如`000001.SZ` `600000.SH` `000300.SH`

#### period - 周期

**level1数据**:
- `tick` - 分笔数据
- `1m` - 1分钟线
- `5m` - 5分钟线
- `15m` - 15分钟线
- `30m` - 30分钟线
- `1h` - 1小时线
- `1d` - 日线
- `1w` - 周线
- `1mon` - 月线
- `1q` - 季度线
- `1hy` - 半年线
- `1y` - 年线

**投研版特色数据**:
- `warehousereceipt` - 期货仓单
- `futureholderrank` - 期货席位
- `interactiveqa` - 互动问答
- `transactioncount1m` - 逐笔成交统计1分钟级
- `transactioncount1d` - 逐笔成交统计日级
- `delistchangebond` - 退市可转债信息
- `replacechangebond` - 待发可转债信息
- `specialtreatment` - ST变更历史
- `northfinancechange1m` - 港股通资金流向1分钟级
- `northfinancechange1d` - 港股通资金流向日级
- `dividendplaninfo` - 红利分配方案信息
- `historycontract` - 过期合约列表
- `optionhistorycontract` - 期权历史信息
- `historymaincontract` - 历史主力合约
- `stoppricedata` - 涨跌停数据
- `snapshotindex` - 快照指标数据

#### 时间范围
用于指定数据请求范围，表示的范围是`[start_time, end_time]`区间（包含前后边界）中最后不多于`count`个数据

- **start_time**: 起始时间，为空则认为是最早的起始时间
- **end_time**: 结束时间，为空则认为是最新的结束时间
- **count**: 数据个数，大于0为正常限制返回个数，等于0为不需要返回，-1为返回全部

通常以`[start_time = '', end_time = '', count = -1]`表示完整数据范围

#### dividend_type - 除权方式
用于K线数据复权计算，对`tick`等其他周期数据无效

- `none` - 不复权
- `front` - 前复权
- `back` - 后复权
- `front_ratio` - 等比前复权
- `back_ratio` - 等比后复权

### 2.4 请求限制

- 全推数据是市场全部合约的切面数据，是高订阅数场景下的有效解决方案
- 单股订阅行情建议订阅数量不超过50。如果订阅数较多，建议直接使用全推数据
- 板块分类信息等静态信息更新频率低，无需频繁下载，按周或按日定期下载更新即可

---

## 3. 接口说明

### 3.1 行情接口

#### 3.1.1 订阅单股行情


**链接**: 
https://dict.thinktrader.net/nativeApi/xtdata.html#%E8%AE%A2%E9%98%85%E5%8D%95%E8%82%A1%E8%A1%8C%E6%83%85

##### 函数方法:
```python
subscribe_quote(stock_code, period='1d', start_time='', end_time='', count=0, callback=None)
```

##### 释义:
订阅单股的行情数据，返回订阅号。数据推送从callback返回，数据类型和period指定的周期对应。数据范围代表请求的历史部分的数据范围，数据返回后会进入缓存，用于保证数据连续，通常情况仅订阅数据时传`count = 0`即可。

##### 参数:
- **stock_code** (string): 合约代码
- **period** (string): 周期
- **start_time** (string): 起始时间
- **end_time** (string): 结束时间
- **count** (int): 数据个数
- **callback**: 数据推送回调
  - 回调定义形式为`on_data(datas)`
  - 回调参数`datas`格式为 `{ stock_code : [data1, data2, ...] }`

##### 回调示例:
```python
def on_data(datas):
    for stock_code in datas:
        print(stock_code, datas[stock_code])
```

##### 返回:
订阅号，订阅成功返回`大于0`，失败返回`-1`

##### 备注:
单股订阅数量不宜过多，详见接口概述-请求限制

---

#### 3.1.2 订阅全推行情

**链接**: 
https://dict.thinktrader.net/nativeApi/xtdata.html#%E8%AE%A2%E9%98%85%E5%85%A8%E6%8E%A8%E8%A1%8C%E6%83%85

##### 函数方法:
```python
subscribe_whole_quote(code_list, callback=None)
```

##### 释义:
订阅全推行情数据，返回订阅号。数据推送从callback返回，数据类型为分笔数据。

##### 参数:
- **code_list** (list): 代码列表，支持传入市场代码或合约代码两种方式
  - 传入市场代码代表订阅全市场，示例：`['SH', 'SZ']`
  - 传入合约代码代表订阅指定的合约，示例：`['600000.SH', '000001.SZ']`
- **callback**: 数据推送回调
  - 回调定义形式为`on_data(datas)`
  - 回调参数`datas`格式为 `{ stock1 : data1, stock2 : data2, ... }`

##### 回调示例:
```python
def on_data(datas):
    for stock_code in datas:
        print(stock_code, datas[stock_code])
```

##### 返回:
订阅号，订阅成功返回`大于0`，失败返回`-1`

##### 备注:
订阅后会首先返回当前最新的全推数据

---

#### 3.1.3 反订阅行情数据

**链接**: 
https://dict.thinktrader.net/nativeApi/xtdata.html#%E5%8F%8D%E8%AE%A2%E9%98%85%E8%A1%8C%E6%83%85%E6%95%B0%E6%8D%AE

##### 函数方法:
```python
unsubscribe_quote(seq)
```

##### 释义:
反订阅行情数据

##### 参数:
- **seq** (int): 订阅时返回的订阅号

##### 返回:
无

---

#### 3.1.4 阻塞线程接收行情回调

**链接**: 
https://dict.thinktrader.net/nativeApi/xtdata.html#%E9%98%BB%E5%A1%9E%E7%BA%BF%E7%A8%8B%E6%8E%A5%E6%94%B6%E8%A1%8C%E6%83%85%E5%9B%9E%E8%B0%83

##### 函数方法:
```python
run()
```

##### 释义:
阻塞当前线程来维持运行状态，一般用于订阅数据后维持运行状态持续处理回调

##### 参数:
无

##### 返回:
无

##### 备注:
实现方式为持续循环sleep，并在唤醒时检查连接状态，若连接断开则抛出异常结束循环

---

#### 3.1.5 订阅模型

**链接**: 
https://dict.thinktrader.net/nativeApi/xtdata.html#%E8%AE%A2%E9%98%85%E6%A8%A1%E5%9E%8B

##### 函数方法:
```python
subscribe_formula(formula_name, stock_code, period, start_time='', end_time='', count=-1, dividend_type=None, extend_param={}, callback=None)
```

##### 释义:
订阅vba模型运行结果，需连接投研端使用

##### 参数:
- **formula_name** (str): 模型名
- **stock_code** (str): 模型主图代码形式如'stkcode.market'，如'000300.SH'
- **period** (str): K线周期类型，可选范围：'tick', '1d', '1m', '3m', '5m', '15m', '30m', '1h', '1w', '1mon', '1q', '1hy', '1y'
- **start_time** (str): 模型运行起始时间，形如:'20200101'，默认为空视为最早
- **end_time** (str): 模型运截止时间，形如:'20200101'，默认为空视为最新
- **count** (int): 模型运行范围为向前count根bar，默认为-1运行所有bar
- **dividend_type** (str): 复权方式，默认为主图除权方式，可选范围：'none', 'front', 'back', 'front_ratio', 'back_ratio'
- **extend_param** (dict): 模型的入参，{参数名:参数值}，形如{'a':1,'__basket':{}}
  - **__basket** (dict): 可选参数，组合模型的股票池权重，形如{'600000.SH':0.06,'000001.SZ':0.01}

##### 返回:
int，订阅成功时为订阅ID，可用于后续反订阅，失败返回-1

##### 备注:
使用该函数时需要补充号本地K线或分笔数据

---

#### 3.1.6 反订阅模型

**链接**: 
https://dict.thinktrader.net/nativeApi/xtdata.html#%E5%8F%8D%E8%AE%A2%E9%98%85%E6%A8%A1%E5%9E%8B

##### 函数方法:
```python
unsubscribe_formula(subID)
```

##### 释义:
反订阅模型

##### 参数:
- **subID** (int): 模型订阅号

##### 返回:
bool，反订阅成功为True，失败为False

---

#### 3.1.7 调用模型

**链接**: 
https://dict.thinktrader.net/nativeApi/xtdata.html#%E8%B0%83%E7%94%A8%E6%A8%A1%E5%9E%8B

##### 函数方法:
```python
call_formula(formula_name, stock_code, period, start_time="", end_time="", count=-1, dividend_type="none", extend_param={})
```

##### 释义:
获取vba模型运行结果，使用前要注意补充本地K线数据或分笔数据

##### 参数:
- **formula_name** (str): 模型名称
- **stock_code** (str): 模型主图代码形式如'stkcode.market'，如'000300.SH'
- **period** (str): K线周期类型，可选范围：'tick', '1d', '1m', '3m', '5m', '15m', '30m', '1h', '1w', '1mon', '1q', '1hy', '1y'
- **start_time** (str): 模型运行起始时间，形如:'20200101'，默认为空视为最早
- **end_time** (str): 模型运行截止时间，形如:'20200101'，默认为空视为最新
- **count** (int): 模型运行范围为向前count根bar，默认为-1运行所有bar
- **dividend_type** (str): 复权方式，默认为主图除权方式，可选范围：'none', 'front', 'back', 'front_ratio', 'back_ratio'
- **extend_param** (dict): 模型的入参，例如{"模型名:参数名": 参数值}，例如在跑模型MA时，{'MA:n1': 1}
  - 入参可以添加`__basket: dict`，组合模型的股票池权重，形如`{'__basket': {'600000.SH': 0.06, '000001.SZ': 0.01}}`
  - 如果在跑一个模型1的时候，模型1调用了模型2，如果只想修改模型2的参数可以传`{'模型2: 参数': 参数值}`

##### 返回:
```python
dict{
    'dbt': 0,  # 返回数据类型，0:全部历史数据
    'timelist': [...],  # 返回数据时间范围list
    'outputs': {'var1': [...], 'var2': [...]}  # 输出变量名：变量值list
}
```

---

#### 3.1.8 批量调用模型

**链接**: 
https://dict.thinktrader.net/nativeApi/xtdata.html#%E6%89%B9%E9%87%8F%E8%B0%83%E7%94%A8%E6%A8%A1%E5%9E%8B

##### 函数方法:
```python
call_formula_batch(formula_names, stock_codes, period, start_time="", end_time="", count=-1, dividend_type="none", extend_params=[])
```

##### 释义:
批量获取vba模型运行结果，使用前要注意补充本地K线数据或分笔数据

##### 参数:
- **formula_names** (list): 包含要批量运行的模型名
- **stock_codes** (list): 包含要批量运行的模型主图代码形式'stkcode.market'，如'000300.SH'
- **period** (str): K线周期类型
- **start_time** (str): 模型运行起始时间
- **end_time** (str): 模型运行截止时间
- **count** (int): 模型运行范围为向前count根bar
- **dividend_type** (str): 复权方式
- **extend_params** (list): 包含每个模型的入参，形如[{"模型名:参数名": 参数值}]

##### 返回:
list[dict]，每个dict包含：
- formula: 模型名
- stock: 品种代码
- argument: 参数
- result: dict参考call_formula返回结果

---

#### 3.1.9 生成因子数据

**链接**: 
https://dict.thinktrader.net/nativeApi/xtdata.html#%E7%94%9F%E6%88%90%E5%9B%A0%E5%AD%90%E6%95%B0%E6%8D%AE

##### 函数方法:
```python
generate_index_data(formula_name, formula_param={}, stock_list=[], period='1d', dividend_type='none', start_time='', end_time='', fill_mode='fixed', fill_value=float('nan'), result_path=None)
```

##### 释义:
在本地生成因子数据文件，文件格式为feather

##### 参数:
- **formula_name** (str): 模型名称
- **formula_param** (dict): 模型参数，例如{'param1': 1.0, 'param2': 'sym'}
- **stock_list** (list): 股票列表
- **period** (str): 周期，可选范围：'1m', '5m', '1d'
- **dividend_type** (str): 复权方式，可选范围：'none', 'front_ratio', 'back_ratio'
- **start_time** (str): 起始时间，格式为'20240101'或'20240101000000'
- **end_time** (str): 结束时间，格式为'20241231'或'20241231235959'
- **fill_mode** (str): 空缺填充方式，可选范围：'fixed'(固定值填充), 'forward'(向前延续)
- **fill_value** (float): 填充数值，float('nan')表示以NaN填充
- **result_path** (str): 结果文件路径，feather格式

##### 返回:
None

##### 备注:
必须连接投研端使用，传入的formula_name需要存在于投研端中

---

#### 3.1.10 获取行情数据

**链接**: 
https://dict.thinktrader.net/nativeApi/xtdata.html#%E8%8E%B7%E5%8F%96%E8%A1%8C%E6%83%85%E6%95%B0%E6%8D%AE

##### 函数方法:
```python
get_market_data(field_list=[], stock_list=[], period='1d', start_time='', end_time='', count=-1, dividend_type='none', fill_data=True)
```

##### 释义:
从缓存获取行情数据，是主动获取行情的主要接口

##### 参数:
- **field_list** (list): 数据字段列表，传空则为全部字段
- **stock_list** (list): 合约代码列表
- **period** (string): 周期
- **start_time** (string): 起始时间
- **end_time** (string): 结束时间
- **count** (int): 数据个数
- **dividend_type** (string): 除权方式
- **fill_data** (bool): 是否向后填充空缺数据

##### 返回:
- **period为K线周期时**（如'1m', '5m', '1d'）:
  - 返回dict `{ field1 : value1, field2 : value2, ... }`
  - field1, field2, ...：数据字段
  - value1, value2, ...：pd.DataFrame数据集，index为stock_list，columns为time_list
  - 各字段对应的DataFrame维度相同、索引相同

- **period为'tick'分笔周期时**:
  - 返回dict `{ stock1 : value1, stock2 : value2, ... }`
  - stock1, stock2, ...：合约代码
  - value1, value2, ...：np.ndarray数据集，按数据时间戳`time`增序排列

##### 备注:
- 获取lv2数据时需要数据终端有lv2数据权限
- 时间范围为闭区间

---

#### 3.1.11 获取本地行情数据

**链接**: 
https://dict.thinktrader.net/nativeApi/xtdata.html#%E8%8E%B7%E5%8F%96%E6%9C%AC%E5%9C%B0%E8%A1%8C%E6%83%85%E6%95%B0%E6%8D%AE

##### 函数方法:
```python
get_local_data(field_list=[], stock_list=[], period='1d', start_time='', end_time='', count=-1, dividend_type='none', fill_data=True, data_dir=data_dir)
```

##### 释义:
从本地数据文件获取行情数据，用于快速批量获取历史部分的行情数据

##### 参数:
- **field_list** (list): 数据字段列表，传空则为全部字段
- **stock_list** (list): 合约代码列表
- **period** (string): 周期
- **start_time** (string): 起始时间
- **end_time** (string): 结束时间
- **count** (int): 数据个数
- **dividend_type** (string): 除权方式
- **fill_data** (bool): 是否向后填充空缺数据
- **data_dir** (string): MiniQmt配套路径的userdata_mini路径

##### 返回:
与`get_market_data`相同

##### 备注:
仅用于获取level1数据

---

#### 3.1.12 获取全推数据

**链接**: 
https://dict.thinktrader.net/nativeApi/xtdata.html#%E8%8E%B7%E5%8F%96%E5%85%A8%E6%8E%A8%E6%95%B0%E6%8D%AE

##### 函数方法:
```python
get_full_tick(code_list)
```

##### 释义:
获取全推数据

##### 参数:
- **code_list** (list): 代码列表，支持传入市场代码或合约代码两种方式
  - 传入市场代码代表订阅全市场，示例：`['SH', 'SZ']`
  - 传入合约代码代表订阅指定的合约，示例：`['600000.SH', '000001.SZ']`

##### 返回:
dict数据集 `{ stock1 : data1, stock2 : data2, ... }`

---

#### 3.1.13 获取除权数据

**链接**: 
https://dict.thinktrader.net/nativeApi/xtdata.html#%E8%8E%B7%E5%8F%96%E9%99%A4%E6%9D%83%E6%95%B0%E6%8D%AE

##### 函数方法:
```python
get_divid_factors(stock_code, start_time='', end_time='')
```

##### 释义:
获取除权数据

##### 参数:
- **stock_code** (string): 合约代码
- **start_time** (string): 起始时间
- **end_time** (string): 结束时间

##### 返回:
pd.DataFrame数据集

---

#### 3.1.14 下载历史行情数据

**链接**: 
https://dict.thinktrader.net/nativeApi/xtdata.html#%E4%B8%8B%E8%BD%BD%E5%8E%86%E5%8F%B2%E8%A1%8C%E6%83%85%E6%95%B0%E6%8D%AE

##### 函数方法1:
```python
download_history_data(stock_code, period, start_time='', end_time='', incrementally=None)
```

##### 释义:
补充历史行情数据

##### 参数:
- **stock_code** (string): 合约代码
- **period** (string): 周期
- **start_time** (string): 起始时间
- **end_time** (string): 结束时间
- **incrementally**: 是否增量下载
  - bool - 是否增量下载
  - None - 使用`start_time`控制，`start_time`为空则增量下载

##### 返回:
无

##### 备注:
同步执行，补充数据完成后返回

---

##### 函数方法2:
```python
download_history_data2(stock_list, period, start_time='', end_time='', callback=None, incrementally=None)
```

##### 释义:
补充历史行情数据，批量版本

##### 参数:
- **stock_list** (list): 合约列表
- **period** (string): 周期
- **start_time** (string): 起始时间
- **end_time** (string): 结束时间
- **callback** (func): 回调函数，参数为进度信息dict
  - total - 总下载个数
  - finished - 已完成个数
  - stockcode - 本地下载完成的合约代码
  - message - 本次信息

##### 回调示例:
```python
def on_progress(data):
    print(data)
    # {'finished': 1, 'total': 50, 'stockcode': '000001.SZ', 'message': ''}
```

##### 返回:
无

##### 备注:
同步执行，补充数据完成后返回，有任务完成时通过回调函数返回进度信息

---

#### 3.1.15 下载过期（退市）合约信息

**链接**: 
https://dict.thinktrader.net/nativeApi/xtdata.html#%E4%B8%8B%E8%BD%BD%E8%BF%87%E6%9C%9F-%E9%80%80%E5%B8%82-%E5%90%88%E7%BA%A6%E4%BF%A1%E6%81%AF

##### 函数方法:
```python
download_history_contracts()
```

##### 释义:
下载过期（退市）合约信息，过期（退市）标的列表可以通过get_stock_list_in_sector获取

##### 参数:
None

##### 返回:
无

##### 备注:
- 同步执行，补充数据完成后返回
- 过期板块名称可以通过`print([i for i in xtdata.get_sector_list() if "过期" in i])`查看
- 下载完成后，可以通过`xtdata.get_instrument_detail()`查看过期（退市）合约信息

---

#### 3.1.16 获取节假日数据

**链接**: 
https://dict.thinktrader.net/nativeApi/xtdata.html#%E8%8E%B7%E5%8F%96%E8%8A%82%E5%81%87%E6%97%A5%E6%95%B0%E6%8D%AE

##### 函数方法:
```python
get_holidays()
```

##### 释义:
获取截止到当年的节假日日期

##### 参数:
无

##### 返回:
list，为8位的日期字符串格式

---

#### 3.1.17 获取交易日历

**链接**: 
https://dict.thinktrader.net/nativeApi/xtdata.html#%E8%8E%B7%E5%8F%96%E4%BA%A4%E6%98%93%E6%97%A5%E5%8E%86

##### 函数方法:
```python
get_trading_calendar(market, start_time='', end_time='')
```

##### 释义:
获取指定市场交易日历

##### 参数:
- **market** (str): 市场
- **start_time** (str): 起始时间，8位字符串。为空表示当前市场首个交易日时间
- **end_time** (str): 结束时间，8位字符串。为空表示当前时间

##### 返回:
返回list，完整的交易日列表

##### 备注:
结束时间可以填写未来时间，获取未来交易日。需要下载节假日列表。

---

#### 3.1.18 可转债基础信息的下载

**链接**: 
https://dict.thinktrader.net/nativeApi/xtdata.html#%E5%8F%AF%E8%BD%AC%E5%80%BA%E5%9F%BA%E7%A1%80%E4%BF%A1%E6%81%AF%E7%9A%84%E4%B8%8B%E8%BD%BD

##### 函数方法:
```python
download_cb_data()
```

##### 释义:
下载全部可转债信息

##### 参数:
无

##### 返回:
无

---

#### 3.1.19 获取可转债基础信息

**链接**: 
https://dict.thinktrader.net/nativeApi/xtdata.html#%E8%8E%B7%E5%8F%96%E5%8F%AF%E8%BD%AC%E5%80%BA%E5%9F%BA%E7%A1%80%E4%BF%A1%E6%81%AF

##### 函数方法:
```python
get_cb_info(stockcode)
```

##### 释义:
返回指定代码的可转债信息

##### 参数:
- **stockcode** (str): 合约代码（例如`600000.SH`）

##### 返回:
dict，可转债信息

**链接**: 
https://dict.thinktrader.net/dictionary/bond.html#%E8%8E%B7%E5%8F%96%E5%8F%AF%E8%BD%AC%E5%80%BA%E4%BF%A1%E6%81%AF

##### 备注:
需要先下载可转债数据

---

#### 3.1.20 获取新股申购信息

**链接**: 
https://dict.thinktrader.net/nativeApi/xtdata.html#%E8%8E%B7%E5%8F%96%E6%96%B0%E8%82%A1%E7%94%B3%E8%B4%AD%E4%BF%A1%E6%81%AF

##### 函数方法:
```python
get_ipo_info(start_time, end_time)
```

##### 释义:
返回所选时间范围的新股申购信息

##### 参数:
- **start_time** (str): 开始日期（如：'20230327'）
- **end_time** (str): 结束日期（如：'20230327'）
- start_time和end_time为空则返回全部数据

##### 返回:
list[dict]，新股申购信息，包含以下字段：
- securityCode (string): 证券代码
- codeName (string): 代码简称
- market (string): 所属市场
- actIssueQty (int): 发行总量，单位：股
- onlineIssueQty (int): 网上发行量，单位：股
- onlineSubCode (string): 申购代码
- onlineSubMaxQty (int): 申购上限，单位：股
- publishPrice (float): 发行价格
- isProfit (int): 是否已盈利，0：上市时尚未盈利，1：上市时已盈利
- industryPe (float): 行业市盈率
- afterPE (float): 发行后市盈率

---

#### 3.1.21 获取可用周期列表

**链接**: 
https://dict.thinktrader.net/nativeApi/xtdata.html#%E8%8E%B7%E5%8F%96%E5%8F%AF%E7%94%A8%E5%91%A8%E6%9C%9F%E5%88%97%E8%A1%A8

##### 函数方法:
```python
get_period_list()
```

##### 释义:
返回可用周期列表

##### 参数:
无

##### 返回:
list，周期列表

---

#### 3.1.22 ETF申赎清单信息下载

**链接**: 
https://dict.thinktrader.net/nativeApi/xtdata.html#etf%E7%94%B3%E8%B5%8E%E6%B8%85%E5%8D%95%E4%BF%A1%E6%81%AF%E4%B8%8B%E8%BD%BD

##### 函数方法:
```python
download_etf_info()
```

##### 释义:
下载所有ETF申赎清单信息

##### 参数:
无

##### 返回:
无

---

#### 3.1.23 ETF申赎清单信息获取

**链接**: 
https://dict.thinktrader.net/nativeApi/xtdata.html#etf%E7%94%B3%E8%B5%8E%E6%B8%85%E5%8D%95%E4%BF%A1%E6%81%AF%E8%8E%B7%E5%8F%96

##### 函数方法:
```python
get_etf_info()
```

##### 释义:
获取所有ETF申赎清单信息

##### 参数:
无

##### 返回:
dict，所有申赎数据

---

#### 3.1.24 节假日下载

**链接**: 
https://dict.thinktrader.net/nativeApi/xtdata.html#%E8%8A%82%E5%81%87%E6%97%A5%E4%B8%8B%E8%BD%BD

##### 函数方法:
```python
download_holiday_data()
```

##### 释义:
下载节假日数据

##### 参数:
无

##### 返回:
无

---

#### 3.1.25 获取最新交易日k线数据

**链接**: 
https://dict.thinktrader.net/nativeApi/xtdata.html#%E8%8E%B7%E5%8F%96%E6%9C%80%E6%96%B0%E4%BA%A4%E6%98%93%E6%97%A5k%E7%BA%BF%E6%95%B0%E6%8D%AE

##### 函数方法:
```python
get_full_kline(field_list=[], stock_list=[], period='1m', start_time='', end_time='', count=1, dividend_type='none', fill_data=True)
```

##### 释义:
获取最新交易日k线全推数据，仅支持最新一个交易日，不包含历史值

##### 参数:
参考`get_market_data`函数

##### 返回:
dict - {field: DataFrame}

---

### 3.2 财务数据接口

#### 3.2.1 获取财务数据

**链接**: 
https://dict.thinktrader.net/nativeApi/xtdata.html#%E8%8E%B7%E5%8F%96%E8%B4%A2%E5%8A%A1%E6%95%B0%E6%8D%AE

##### 函数方法:
```python
get_financial_data(stock_list, table_list=[], start_time='', end_time='', report_type='report_time')
```

##### 释义:
获取财务数据

##### 参数:
- **stock_list** (list): 合约代码列表
- **table_list** (list): 财务数据表名称列表
  - 'Balance' - 资产负债表
  - 'Income' - 利润表
  - 'CashFlow' - 现金流量表
  - 'Capital' - 股本表
  - 'Holdernum' - 股东数
  - 'Top10holder' - 十大股东
  - 'Top10flowholder' - 十大流通股东
  - 'Pershareindex' - 每股指标
- **start_time** (string): 起始时间
- **end_time** (string): 结束时间
- **report_type** (string): 报表筛选方式
  - 'report_time' - 截止日期
  - 'announce_time' - 披露日期

##### 返回:
dict数据集 `{ stock1 : datas1, stock2 : data2, ... }`
- stock1, stock2, ...：合约代码
- datas1, datas2, ...：dict数据集 `{ table1 : table_data1, table2 : table_data2, ... }`
  - table1, table2, ...：财务数据表名
  - table_data1, table_data2, ...：pd.DataFrame数据集

---

#### 3.2.2 下载财务数据

**链接**: 
https://dict.thinktrader.net/nativeApi/xtdata.html#%E4%B8%8B%E8%BD%BD%E8%B4%A2%E5%8A%A1%E6%95%B0%E6%8D%AE

##### 函数方法1:
```python
download_financial_data(stock_list, table_list=[])
```

##### 释义:
下载财务数据

##### 参数:
- **stock_list** (list): 合约代码列表
- **table_list** (list): 财务数据表名列表

##### 返回:
无

##### 备注:
同步执行，补充数据完成后返回

---

##### 函数方法2:
```python
download_financial_data2(stock_list, table_list=[], start_time='', end_time='', callback=None)
```

##### 释义:
下载财务数据

##### 参数:
- **stock_list** (list): 合约代码列表
- **table_list** (list): 财务数据表名列表
- **start_time** (string): 起始时间
- **end_time** (string): 结束时间（以`m_anntime`披露日期字段，按`[start_time, end_time]`范围筛选）
- **callback** (func): 回调函数，参数为进度信息dict
  - total - 总下载个数
  - finished - 已完成个数
  - stockcode - 本地下载完成的合约代码
  - message - 本次信息

##### 回调示例:
```python
def on_progress(data):
    print(data)
    # {'finished': 1, 'total': 50, 'stockcode': '000001.SZ', 'message': ''}
```

##### 返回:
无

##### 备注:
同步执行，补充数据完成后返回

---

### 3.3 基础行情信息

#### 3.3.1 获取合约基础信息

**链接**: 
https://dict.thinktrader.net/nativeApi/xtdata.html#%E8%8E%B7%E5%8F%96%E5%90%88%E7%BA%A6%E5%9F%BA%E7%A1%80%E4%BF%A1%E6%81%AF

##### 函数方法:
```python
get_instrument_detail(stock_code, iscomplete)
```

##### 释义:
获取合约基础信息

##### 参数:
- **stock_code** (string): 合约代码
- **iscomplete** (bool): 是否获取全部字段，默认为False

##### 返回:
dict数据字典，`{ field1 : value1, field2 : value2, ... }`，找不到指定合约时返回`None`

**iscomplete为False时**，返回以下字段：
- ExchangeID (string): 合约市场代码
- InstrumentID (string): 合约代码
- InstrumentName (string): 合约名称
- ProductID (string): 合约的品种ID(期货)
- ProductName (string): 合约的品种名称(期货)
- ExchangeCode (string): 交易所代码
- UniCode (string): 统一规则代码
- CreateDate (str): 上市日期(期货)
- OpenDate (str): IPO日期(股票)
- ExpireDate (int): 退市日或者到期日
- PreClose (float): 前收盘价格
- SettlementPrice (float): 前结算价格
- UpStopPrice (float): 当日涨停价
- DownStopPrice (float): 当日跌停价
- FloatVolume (float): 流通股本
- TotalVolume (float): 总股本
- LongMarginRatio (float): 多头保证金率
- ShortMarginRatio (float): 空头保证金率
- PriceTick (float): 最小价格变动单位
- VolumeMultiple (int): 合约乘数(对期货以外的品种，默认是1)
- MainContract (int): 主力合约标记
- LastVolume (int): 昨日持仓量
- InstrumentStatus (int): 合约停牌状态
- IsTrading (bool): 合约是否可交易
- IsRecent (bool): 是否是近月合约
- OpenInterestMultiple (int): 交割月持仓倍数

**iscomplete为True时**，增加会返回更多合约信息字段，详见附录-合约信息字段列表

##### 备注:
- 可用于检查合约代码是否正确
- 合约基础信息`CreateDate` `OpenDate`字段类型由`int`调整为`str`

---

#### 3.3.2 获取合约类型

**链接**: 
https://dict.thinktrader.net/nativeApi/xtdata.html#%E8%8E%B7%E5%8F%96%E5%90%88%E7%BA%A6%E7%B1%BB%E5%9E%8B

##### 函数方法:
```python
get_instrument_type(stock_code)
```

##### 释义:
获取合约类型

##### 参数:
- **stock_code** (string): 合约代码

##### 返回:
dict数据字典，`{ type1 : value1, type2 : value2, ... }`，找不到指定合约时返回`None`
- type1, type2, ...：string 合约类型
- value1, value2, ...：bool 是否为该类合约

合约类型包括：
- 'index' - 指数
- 'stock' - 股票
- 'fund' - 基金
- 'etf' - ETF

---

#### 3.3.3 获取交易日列表

**链接**: 
https://dict.thinktrader.net/nativeApi/xtdata.html#%E8%8E%B7%E5%8F%96%E4%BA%A4%E6%98%93%E6%97%A5%E5%88%97%E8%A1%A8

##### 函数方法:
```python
get_trading_dates(market, start_time='', end_time='', count=-1)
```

##### 释义:
获取交易日列表

##### 参数:
- **market** (string): 市场代码
- **start_time** (string): 起始时间
- **end_time** (string): 结束时间
- **count** (int): 数据个数

##### 返回:
list，时间戳列表，`[ date1, date2, ... ]`

---

#### 3.3.4 获取板块列表

**链接**: 
https://dict.thinktrader.net/nativeApi/xtdata.html#%E8%8E%B7%E5%8F%96%E6%9D%BF%E5%9D%97%E5%88%97%E8%A1%A8

##### 函数方法:
```python
get_sector_list()
```

##### 释义:
获取板块列表

##### 参数:
无

##### 返回:
list，板块列表，`[ sector1, sector2, ... ]`

##### 备注:
需要下载板块分类信息

---

#### 3.3.5 获取板块成分股列表

**链接**: 
https://dict.thinktrader.net/nativeApi/xtdata.html#%E8%8E%B7%E5%8F%96%E6%9D%BF%E5%9D%97%E6%88%90%E5%88%86%E8%82%A1%E5%88%97%E8%A1%A8

##### 函数方法:
```python
get_stock_list_in_sector(sector_name)
```

##### 释义:
获取板块成分股列表

##### 参数:
- **sector_name** (string): 版块名称

##### 返回:
list，成分股列表，`[ stock1, stock2, ... ]`

##### 备注:
需要板块分类信息

---

#### 3.3.6 下载板块分类信息

**链接**: 
https://dict.thinktrader.net/nativeApi/xtdata.html#%E4%B8%8B%E8%BD%BD%E6%9D%BF%E5%9D%97%E5%88%86%E7%B1%BB%E4%BF%A1%E6%81%AF

##### 函数方法:
```python
download_sector_data()
```

##### 释义:
下载板块分类信息

##### 参数:
无

##### 返回:
无

##### 备注:
同步执行，下载完成后返回

---

#### 3.3.7 创建板块目录节点

**链接**: 
https://dict.thinktrader.net/nativeApi/xtdata.html#%E5%88%9B%E5%BB%BA%E6%9D%BF%E5%9D%97%E7%9B%AE%E5%BD%95%E8%8A%82%E7%82%B9

##### 函数方法:
```python
create_sector_folder(parent_node, folder_name, overwrite)
```

##### 释义:
创建板块目录节点

##### 参数:
- **parent_node** (string): 父节点，' '为'我的'（默认目录）
- **folder_name** (string): 要创建的板块目录名称
- **overwrite** (bool): 是否覆盖，如果目标节点已存在，为True时跳过，为False时在folder_name后增加数字编号。默认为True

##### 返回:
folder_name2 (string): 实际创建的板块目录名

---

#### 3.3.8 创建板块

**链接**: 
https://dict.thinktrader.net/nativeApi/xtdata.html#%E5%88%9B%E5%BB%BA%E6%9D%BF%E5%9D%97

##### 函数方法:
```python
create_sector(parent_node, sector_name, overwrite)
```

##### 释义:
创建板块

##### 参数:
- **parent_node** (string): 父节点，' '为'我的'（默认目录）
- **sector_name** (string): 板块名称
- **overwrite** (bool): 是否覆盖，默认为True

##### 返回:
sector_name2 (string): 实际创建的板块名

---

#### 3.3.9 添加自定义板块

**链接**: 
https://dict.thinktrader.net/nativeApi/xtdata.html#%E6%B7%BB%E5%8A%A0%E8%87%AA%E5%AE%9A%E4%B9%89%E6%9D%BF%E5%9D%97

##### 函数方法:
```python
add_sector(sector_name, stock_list)
```

##### 释义:
添加自定义板块

##### 参数:
- **sector_name** (string): 板块名称
- **stock_list** (list): 成分股列表

##### 返回:
无

---

#### 3.3.10 移除板块成分股

**链接**: 
https://dict.thinktrader.net/nativeApi/xtdata.html#%E7%A7%BB%E9%99%A4%E6%9D%BF%E5%9D%97%E6%88%90%E5%88%86%E8%82%A1

##### 函数方法:
```python
remove_stock_from_sector(sector_name, stock_list)
```

##### 释义:
移除板块成分股

##### 参数:
- **sector_name** (string): 板块名称
- **stock_list** (list): 成分股列表

##### 返回:
result (bool): 操作成功为True，失败为False

---

#### 3.3.11 移除自定义板块

**链接**: 
https://dict.thinktrader.net/nativeApi/xtdata.html#%E7%A7%BB%E9%99%A4%E8%87%AA%E5%AE%9A%E4%B9%89%E6%9D%BF%E5%9D%97

##### 函数方法:
```python
remove_sector(sector_name)
```

##### 释义:
移除自定义板块

##### 参数:
- **sector_name** (string): 板块名称

##### 返回:
无

---

#### 3.3.12 重置板块

**链接**: 
https://dict.thinktrader.net/nativeApi/xtdata.html#%E9%87%8D%E7%BD%AE%E6%9D%BF%E5%9D%97

##### 函数方法:
```python
reset_sector(sector_name, stock_list)
```

##### 释义:
重置板块

##### 参数:
- **sector_name** (string): 板块名称
- **stock_list** (list): 成分股列表

##### 返回:
result (bool): 操作成功为True，失败为False

---

#### 3.3.13 获取指数成分权重信息

**链接**: 
https://dict.thinktrader.net/nativeApi/xtdata.html#%E8%8E%B7%E5%8F%96%E6%8C%87%E6%95%B0%E6%88%90%E5%88%86%E6%9D%83%E9%87%8D%E4%BF%A1%E6%81%AF

##### 函数方法:
```python
get_index_weight(index_code)
```

##### 释义:
获取指数成分权重信息

##### 参数:
- **index_code** (string): 指数代码

##### 返回:
dict数据字典，`{ stock1 : weight1, stock2 : weight2, ... }`

##### 备注:
需要下载指数成分权重信息

---

#### 3.3.14 下载指数成分权重信息

**链接**: 
https://dict.thinktrader.net/nativeApi/xtdata.html#%E4%B8%8B%E8%BD%BD%E6%8C%87%E6%95%B0%E6%88%90%E5%88%86%E6%9D%83%E9%87%8D%E4%BF%A1%E6%81%AF

##### 函数方法:
```python
download_index_weight()
```

##### 释义:
下载指数成分权重信息

##### 参数:
无

##### 返回:
无

##### 备注:
同步执行，下载完成后返回

---

## 4. 附录

### 4.1 行情数据字段列表

#### 4.1.1 tick - 分笔数据

```python
'time'              # 时间戳
'lastPrice'         # 最新价
'open'              # 开盘价
'high'              # 最高价
'low'               # 最低价
'lastClose'         # 前收盘价
'amount'            # 成交总额
'volume'            # 成交总量
'pvolume'           # 原始成交总量
'stockStatus'       # 证券状态
'openInt'           # 持仓量
'lastSettlementPrice' # 前结算
'askPrice'          # 委卖价
'bidPrice'          # 委买价
'askVol'            # 委卖量
'bidVol'            # 委买量
'transactionNum'    # 成交笔数
```

---

#### 4.1.2 1m / 5m / 1d - K线数据

```python
'time'              # 时间戳
'open'              # 开盘价
'high'              # 最高价
'low'               # 最低价
'close'             # 收盘价
'volume'            # 成交量
'amount'            # 成交额
'settelementPrice'  # 今结算
'openInterest'      # 持仓量
'preClose'          # 前收价
'suspendFlag'       # 停牌标记 0-正常 1-停牌 -1-当日起复牌
```

---

#### 4.1.3 除权数据

```python
'interest'          # 每股股利（税前，元）
'stockBonus'        # 每股红股（股）
'stockGift'         # 每股转增股本（股）
'allotNum'          # 每股配股数（股）
'allotPrice'        # 配股价格（元）
'gugai'             # 是否股改
'dr'                # 除权系数
```

---

#### 4.1.4 l2quote - level2实时行情快照

```python
'time'              # 时间戳
'lastPrice'         # 最新价
'open'              # 开盘价
'high'              # 最高价
'low'               # 最低价
'amount'            # 成交额
'volume'            # 成交总量
'pvolume'           # 原始成交总量
'openInt'           # 持仓量
'stockStatus'       # 证券状态
'transactionNum'    # 成交笔数
'lastClose'         # 前收盘价
'lastSettlementPrice' # 前结算
'settlementPrice'   # 今结算
'pe'                # 市盈率
'askPrice'          # 多档委卖价
'bidPrice'          # 多档委买价
'askVol'            # 多档委卖量
'bidVol'            # 多档委买量
```

---

#### 4.1.5 l2order - level2逐笔委托

```python
'time'              # 时间戳
'price'             # 委托价
'volume'            # 委托量
'entrustNo'         # 委托号
'entrustType'       # 委托类型
'entrustDirection'  # 委托方向
```

---

#### 4.1.6 l2transaction - level2逐笔成交

```python
'time'              # 时间戳
'price'             # 成交价
'volume'            # 成交量
'amount'            # 成交额
'tradeIndex'        # 成交记录号
'buyNo'             # 买方委托号
'sellNo'            # 卖方委托号
'tradeType'         # 成交类型
'tradeFlag'         # 成交标志
```

---

#### 4.1.7 l2quoteaux - level2实时行情补充（总买总卖）

```python
'time'                  # 时间戳
'avgBidPrice'           # 委买均价
'totalBidQuantity'      # 委买总量
'avgOffPrice'           # 委卖均价
'totalOffQuantity'      # 委卖总量
'withdrawBidQuantity'   # 买入撤单总量
'withdrawBidAmount'     # 买入撤单总额
'withdrawOffQuantity'   # 卖出撤单总量
'withdrawOffAmount'     # 卖出撤单总额
```

---

#### 4.1.8 l2orderqueue - level2委买委卖一档委托队列

```python
'time'              # 时间戳
'bidLevelPrice'     # 委买价
'bidLevelVolume'    # 委买量
'offerLevelPrice'   # 委卖价
'offerLevelVolume'  # 委卖量
'bidLevelNumber'    # 委买数量
'offLevelNumber'    # 委卖数量
```

---

### 4.2 数据字典

#### 4.2.1 证券状态

```
0, 10  - 默认为未知
11     - 开盘前S
12     - 集合竞价时段C
13     - 连续交易T
14     - 休市B
15     - 闭市E
16     - 波动性中断V
17     - 临时停牌P
18     - 收盘集合竞价U
19     - 盘中集合竞价M
20     - 暂停交易至闭市N
21     - 获取字段异常
22     - 盘后固定价格行情
23     - 盘后固定价格行情完毕
```

---

#### 4.2.2 委托类型

level2逐笔委托 - `entrustType` 委托类型
level2逐笔成交 - `tradeType` 成交类型

```
0 - 未知
1 - 正常交易业务
2 - 即时成交剩余撤销
3 - ETF基金申报
4 - 最优五档即时成交剩余撤销
5 - 全额成交或撤销
6 - 本方最优价格
7 - 对手方最优价格
```

---

#### 4.2.3 委托方向

level2逐笔委托 - `entrustDirection` 委托方向
注：上交所的撤单信息在逐笔委托的委托方向，区分撤买撤卖

```
1 - 买入
2 - 卖出
3 - 撤买（上交所）
4 - 撤卖（上交所）
```

---

#### 4.2.4 成交标志

level2逐笔成交 - `tradeFlag` 成交标志
注：深交所的在逐笔成交的成交标志，只有撤单，没有方向

```
0 - 未知
1 - 外盘
2 - 内盘
3 - 撤单（深交所）
```

---

#### 4.2.5 现金替代标志

ETF申赎清单成份股现金替代标志

```
0 - 禁止现金替代（必须有股票）
1 - 允许现金替代（先用股票，股票不足的话用现金替代）
2 - 必须现金替代
3 - 非沪市（股票）退补现金替代
4 - 非沪市（股票）必须现金替代
5 - 非沪深退补现金替代
6 - 非沪深必须现金替代
7 - 港市退补现金替代（仅适用于跨沪深ETF产品）
8 - 港市必须现金替代（仅适用于跨沪深港ETF产品）
```

---

### 4.3 财务数据字段列表

#### 4.3.1 Balance - 资产负债表

```python
'm_anntime'         # 披露日期
'm_timetag'         # 截止日期
'cash_equivalents'  # 货币资金
'tradable_fin_assets' # 交易性金融资产
'bill_receivable'   # 应收票据
'account_receivable' # 应收账款
'advance_payment'   # 预付款项
'other_receivable'  # 其他应收款
'inventories'       # 存货
'other_current_assets' # 其他流动资产
'total_current_assets' # 流动资产合计
'fin_assets_avail_for_sale' # 可供出售金融资产
'held_to_mty_invest' # 持有至到期投资
'long_term_eqy_invest' # 长期股权投资
'invest_real_estate' # 投资性房地产
'fix_assets'        # 固定资产
'constru_in_process' # 在建工程
'intang_assets'     # 无形资产
'goodwill'          # 商誉
'long_deferred_expense' # 长期待摊费用
'deferred_tax_assets' # 递延所得税资产
'total_non_current_assets' # 非流动资产合计
'tot_assets'        # 资产总计
'shortterm_loan'    # 短期借款
'notes_payable'     # 应付票据
'accounts_payable'  # 应付账款
'advance_peceipts'  # 预收账款
'empl_ben_payable'  # 应付职工薪酬
'taxes_surcharges_payable' # 应交税费
'int_payable'       # 应付利息
'dividend_payable'  # 应付股利
'other_payable'     # 其他应付款
'non_current_liability_in_one_year' # 一年内到期的非流动负债
'other_current_liability' # 其他流动负债
'total_current_liability' # 流动负债合计
'long_term_loans'   # 长期借款
'bonds_payable'     # 应付债券
'longterm_account_payable' # 长期应付款
'deferred_tax_liab' # 递延所得税负债
'other_non_current_liabilities' # 其他非流动负债
'non_current_liabilities' # 非流动负债合计
'tot_liab'          # 负债合计
'cap_stk'           # 实收资本(或股本)
'cap_rsrv'          # 资本公积
'surplus_rsrv'      # 盈余公积
'undistributed_profit' # 未分配利润
'tot_shrhldr_eqy_excl_min_int' # 归属于母公司股东权益合计
'minority_int'      # 少数股东权益
'total_equity'      # 所有者权益合计
'tot_liab_shrhldr_eqy' # 负债和股东权益总计
```

---

#### 4.3.2 Income - 利润表

```python
'm_anntime'         # 披露日期
'm_timetag'         # 截止日期
'revenue'           # 营业总收入
'revenue_inc'       # 营业收入
'total_expense'     # 营业成本
'less_taxes_surcharges_ops' # 营业税金及附加
'sale_expense'      # 销售费用
'less_gerl_admin_exp' # 管理费用
'financial_expense' # 财务费用
'less_impair_loss_assets' # 资产减值损失
'plus_net_invest_inc' # 投资收益
'incl_inc_invest_assoc_jv_entp' # 联营企业和合营企业的投资收益
'oper_profit'       # 营业利润
'plus_non_oper_rev' # 营业外收入
'less_non_oper_exp' # 营业外支出
'tot_profit'        # 利润总额
'inc_tax'           # 所得税费用
'net_profit_incl_min_int_inc' # 净利润
'net_profit_excl_min_int_inc' # 归属于母公司所有者的净利润
'minority_int_inc'  # 少数股东损益
's_fa_eps_basic'    # 基本每股收益
's_fa_eps_diluted'  # 稀释每股收益
'total_income'      # 综合收益总额
'other_compreh_inc' # 其他收益
```

---

#### 4.3.3 CashFlow - 现金流量表

```python
'm_anntime'         # 披露日期
'm_timetag'         # 截止日期
'goods_sale_and_service_render_cash' # 销售商品、提供劳务收到的现金
'tax_levy_refund'   # 收到的税费与返还
'other_cash_recp_ral_oper_act' # 收到的其他与经营活动有关的现金
'stot_cash_inflows_oper_act' # 经营活动现金流入小计
'goods_and_services_cash_paid' # 购买商品、接受劳务支付的现金
'cash_pay_beh_empl' # 支付给职工以及为职工支付的现金
'pay_all_typ_tax'   # 支付的各项税费
'other_cash_pay_ral_oper_act' # 支付其他与经营活动有关的现金
'stot_cash_outflows_oper_act' # 经营活动现金流出小计
'net_cash_flows_oper_act' # 经营活动产生的现金流量净额
'cash_recp_disp_withdrwl_invest' # 收回投资所收到的现金
'cash_recp_return_invest' # 取得投资收益所收到的现金
'net_cash_recp_disp_fiolta' # 处置固定资产、无形资产和其他长期投资收到的现金
'other_cash_recp_ral_inv_act' # 收到的其他与投资活动有关的现金
'stot_cash_inflows_inv_act' # 投资活动现金流入小计
'cash_pay_acq_const_fiolta' # 购建固定资产、无形资产和其他长期投资支付的现金
'stot_cash_outflows_inv_act' # 投资活动现金流出小计
'net_cash_flows_inv_act' # 投资活动产生的现金流量净额
'cash_recp_cap_contrib' # 吸收投资收到的现金
'cash_recp_borrow'  # 取得借款收到的现金
'other_cash_recp_ral_fnc_act' # 收到其他与筹资活动有关的现金
'stot_cash_inflows_fnc_act' # 筹资活动现金流入小计
'cash_prepay_amt_borr' # 偿还债务支付现金
'cash_pay_dist_dpcp_int_exp' # 分配股利、利润或偿付利息支付的现金
'other_cash_pay_ral_fnc_act' # 支付其他与筹资的现金
'stot_cash_outflows_fnc_act' # 筹资活动现金流出小计
'net_cash_flows_fnc_act' # 筹资活动产生的现金流量净额
'eff_fx_flu_cash'   # 汇率变动对现金的影响
'net_incr_cash_cash_equ' # 现金及现金等价物净增加额
'cash_cash_equ_beg_period' # 期初现金及现金等价物余额
'cash_cash_equ_end_period' # 期末现金及现金等价物余额
```

---

#### 4.3.4 PershareIndex - 主要指标

```python
'm_anntime'         # 公告日
'm_timetag'         # 报告截止日
's_fa_ocfps'        # 每股经营活动现金流量
's_fa_bps'          # 每股净资产
's_fa_eps_basic'    # 基本每股收益
's_fa_eps_diluted'  # 稀释每股收益
's_fa_undistributedps' # 每股未分配利润
's_fa_surpluscapitalps' # 每股资本公积金
'adjusted_earnings_per_share' # 扣非每股收益
'du_return_on_equity' # 净资产收益率
'sales_gross_profit' # 销售毛利率
'inc_revenue_rate'  # 主营收入同比增长
'du_profit_rate'    # 净利润同比增长
'inc_net_profit_rate' # 归属于母公司所有者的净利润同比增长
'adjusted_net_profit_rate' # 扣非净利润同比增长
'equity_roe'        # 加权净资产收益率
'net_roe'           # 摊薄净资产收益率
'total_roe'         # 摊薄总资产收益率
'gross_profit'      # 毛利率
'net_profit'        # 净利率
'actual_tax_rate'   # 实际税率
```

---

#### 4.3.5 Capital - 股本表

```python
'm_anntime'         # 公告日
'm_timetag'         # 报告截止日
'total_capital'     # 总股本
'circulating_capital' # 已上市流通A股
'restrict_circulating_capital' # 限售流通股份
```

---

#### 4.3.6 Top10holder/Top10flowholder - 十大股东/十大流通股东

```python
'declareDate'       # 公告日期
'endDate'           # 截止日期
'name'              # 股东名称
'type'              # 股东类型
'quantity'          # 持股数量
'reason'            # 变动原因
'ratio'             # 持股比例
'nature'            # 股份性质
'rank'              # 持股排名
```

---

#### 4.3.7 Holdernum - 股东数

```python
'declareDate'       # 公告日期
'endDate'           # 截止日期
'shareholder'       # 股东总数
'shareholderA'      # A股东户数
'shareholderB'      # B股东户数
'shareholderH'      # H股东户数
'shareholderFloat'  # 已流通股东户数
'shareholderOther'  # 未流通股东户数
```

---

### 4.4 合约信息字段列表

```python
'ExchangeID'        # 合约市场代码
'InstrumentID'      # 合约代码
'InstrumentName'    # 合约名称
'Abbreviation'      # 合约名称的拼音简写
'ProductID'         # 合约的品种ID（期货）
'ProductName'       # 合约的品种名称（期货）
'UnderlyingCode'    # 标的合约
'ExtendName'        # 扩位名称
'ExchangeCode'      # 交易所代码
'RzrkCode'          # rzrk代码
'UniCode'           # 统一规则代码
'CreateDate'        # 上市日期（期货）
'OpenDate'          # IPO日期（股票）
'ExpireDate'        # 退市日或者到期日
'PreClose'          # 前收盘价格
'SettlementPrice'   # 前结算价格
'UpStopPrice'       # 当日涨停价
'DownStopPrice'     # 当日跌停价
'FloatVolume'       # 流通股本
'TotalVolume'       # 总股本
'AccumulatedInterest' # 自上市付息日起的累积未付利息额（债券）
'LongMarginRatio'   # 多头保证金率
'ShortMarginRatio'  # 空头保证金率
'PriceTick'         # 最小变价单位
'VolumeMultiple'    # 合约乘数（对期货以外的品种，默认是1）
'MainContract'      # 主力合约标记，1、2、3分别表示第一主力合约，第二主力合约，第三主力合约
'MaxMarketOrderVolume' # 市价单最大下单量
'MinMarketOrderVolume' # 市价单最小下单量
'MaxLimitOrderVolume' # 限价单最大下单量
'MinLimitOrderVolume' # 限价单最小下单量
'MaxMarginSideAlgorithm' # 上期所大单边的处理算法
'DayCountFromIPO'   # 自IPO起经历的交易日总数
'LastVolume'        # 昨日持仓量
'InstrumentStatus'  # 合约停牌状态
'IsTrading'         # 合约是否可交易
'IsRecent'          # 是否是近月合约
'IsContinuous'      # 是否是连续合约
'bNotProfitable'    # 是否非盈利状态
'bDualClass'        # 是否同股不同权
'ContinueType'      # 连续合约类型
'secuCategory'      # 证券分类
'secuAttri'         # 证券属性
'MaxMarketSellOrderVolume' # 市价卖单最大单笔下单量
'MinMarketSellOrderVolume' # 市价卖单最小单笔下单量
'MaxLimitSellOrderVolume' # 限价卖单最大单笔下单量
'MinLimitSellOrderVolume' # 限价卖单最小单笔下单量
'MaxFixedBuyOrderVol' # 盘后定价委托数量的上限（买）
'MinFixedBuyOrderVol' # 盘后定价委托数量的下限（买）
'MaxFixedSellOrderVol' # 盘后定价委托数量的上限（卖）
'MinFixedSellOrderVol' # 盘后定价委托数量的下限（卖）
'HSGTFlag'          # 标识港股是否为沪港通或深港通标的证券
'BondParValue'      # 债券面值
'QualifiedType'     # 投资者适当性管理分类
'PriceTickType'     # 价差类别（港股用）
'tradingStatus'     # 交易状态
'OptUnit'           # 期权合约单位
'MarginUnit'        # 期权单位保证金
'OptUndlCode'       # 期权标的证券代码或可转债正股标的证券代码
'OptUndlMarket'     # 期权标的证券市场或可转债正股标的证券市场
'OptLotSize'        # 期权整手数
'OptExercisePrice'  # 期权行权价或可转债转股价
'NeeqExeType'       # 全国股转转让类型
'OptExchFixedMargin' # 交易所期权合约保证金不变部分
'OptExchMiniMargin' # 交易所期权合约最小保证金
'Ccy'               # 币种
'IbSecType'         # IB安全类型，期货或股票
'OptUndlRiskFreeRate' # 期权标的无风险利率
'OptUndlHistoryRate' # 期权标的历史波动率
'EndDelivDate'      # 期权行权终止日
'RegisteredCapital' # 注册资本（单位:百万）
'MaxOrderPriceRange' # 最大有效申报范围
'MinOrderPriceRange' # 最小有效申报范围
'VoteRightRatio'    # 同股同权比例
'm_nMinRepurchaseDaysLimit' # 最小回购天数
'm_nMaxRepurchaseDaysLimit' # 最大回购天数
'DeliveryYear'      # 交割年份
'DeliveryMonth'     # 交割月
'ContractType'      # 标识期权
'ProductTradeQuota' # 期货品种交易配额
'ContractTradeQuota' # 期货合约交易配额
'ProductOpenInterestQuota' # 期货品种持仓配额
'ContractOpenInterestQuota' # 期货合约持仓配额
'ChargeType'        # 期货和期权手续费方式，0-未知，1-按元/手，2-按费率
'ChargeOpen'        # 开仓手续费率，-1表示没有
'ChargeClose'       # 平仓手续费率，-1表示没有
'ChargeTodayOpen'   # 开今仓（日内开仓）手续费率，-1表示没有
'ChargeTodayClose'  # 平今仓（日内平仓）手续费率，-1表示没有
'OptionType'        # 期权类型，-1为非期权，0为期权认购，1为期权认沽
'OpenInterestMultiple' # 交割月持仓倍数
```

---

### 4.5 代码示例

#### 4.5.1 时间戳转换

```python
import time

def conv_time(ct):
    '''
    conv_time(1476374400000) --> '20161014000000.000'
    '''
    local_time = time.localtime(ct / 1000)
    data_head = time.strftime('%Y%m%d%H%M%S', local_time)
    data_secs = (ct - int(ct)) * 1000
    time_stamp = '%s.%03d' % (data_head, data_secs)
    return time_stamp
```

---

## 文档结束

**最后更新时间**: 2025/11/3 14:59:16

**客服联系方式**:
- 客服QQ: 810315303
- 联系电话: 18309226715

**相关链接**:

迅投知识库主页:
https://dict.thinktrader.net/

XtQuant快速开始:
https://dict.thinktrader.net/nativeApi/start_now.html

XtQuant.Xttrade交易模块:
https://dict.thinktrader.net/nativeApi/xttrader.html

完整实例:
https://dict.thinktrader.net/nativeApi/code_examples.html

常见问题:
https://dict.thinktrader.net/nativeApi/question_function.html

xtquant版本下载:
https://dict.thinktrader.net/nativeApi/download_xtquant.html
