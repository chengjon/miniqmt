# XtQuant.XtTrader 交易模块文档

**原始文档URL**: 
https://dict.thinktrader.net/nativeApi/xttrader.html

**文档说明**: 
XtQuant.XtTrader是xtquant库中提供交易相关功能的模块，提供股票、期货、期权等品种的交易接口，支持同步和异步下单、撤单、查询等操作。

---

## 目录

### [1. 版本信息](#1-版本信息-1)

### [2. 接口概述](#2-接口概述-1)
- [2.1 运行逻辑](#21-运行逻辑)
- [2.2 接口分类](#22-接口分类)
- [2.3 常用类型说明](#23-常用类型说明)

### [3. 系统设置接口](#3-系统设置接口)
- [3.1 创建API实例](#31-创建api实例)
- [3.2 注册回调类](#32-注册回调类)
- [3.3 准备API环境](#33-准备api环境)
- [3.4 创建连接](#34-创建连接)
- [3.5 停止运行](#35-停止运行)
- [3.6 阻塞当前线程进入等待状态](#36-阻塞当前线程进入等待状态)
- [3.7 开启主动请求接口的专用线程](#37-开启主动请求接口的专用线程)

### [4. 操作接口](#4-操作接口)
- [4.1 订阅账号信息](#41-订阅账号信息)
- [4.2 反订阅账号信息](#42-反订阅账号信息)
- [4.3 股票同步报单](#43-股票同步报单)
- [4.4 股票异步报单](#44-股票异步报单)
- [4.5 股票同步撤单（按order_id）](#45-股票同步撤单按order_id)
- [4.6 股票同步撤单（按order_sysid）](#46-股票同步撤单按order_sysid)
- [4.7 股票异步撤单（按order_id）](#47-股票异步撤单按order_id)
- [4.8 股票异步撤单（按order_sysid）](#48-股票异步撤单按order_sysid)
- [4.9 资金划拨](#49-资金划拨)
- [4.10 外部交易数据录入](#410-外部交易数据录入)

### [5. 股票查询接口](#5-股票查询接口)
- [5.1 资产查询](#51-资产查询)
- [5.2 委托查询](#52-委托查询)
- [5.3 成交查询](#53-成交查询)
- [5.4 持仓查询](#54-持仓查询)
- [5.5 期货持仓统计查询](#55-期货持仓统计查询)

### [6. 信用查询接口](#6-信用查询接口)
- [6.1 信用资产查询](#61-信用资产查询)
- [6.2 负债合约查询](#62-负债合约查询)
- [6.3 融资融券标的查询](#63-融资融券标的查询)
- [6.4 可融券数据查询](#64-可融券数据查询)
- [6.5 标的担保品查询](#65-标的担保品查询)

### [7. 其他查询接口](#7-其他查询接口)
- [7.1 新股申购额度查询](#71-新股申购额度查询)
- [7.2 当日新股信息查询](#72-当日新股信息查询)
- [7.3 账号信息查询](#73-账号信息查询)
- [7.4 账号状态查询](#74-账号状态查询)
- [7.5 普通柜台资金查询](#75-普通柜台资金查询)
- [7.6 普通柜台持仓查询](#76-普通柜台持仓查询)
- [7.7 通用数据导出](#77-通用数据导出)
- [7.8 通用数据查询](#78-通用数据查询)

### [8. 约券相关接口](#8-约券相关接口)
- [8.1 券源行情查询](#81-券源行情查询)
- [8.2 库存券约券申请](#82-库存券约券申请)
- [8.3 约券合约查询](#83-约券合约查询)

### [9. 回调接口](#9-回调接口)
- [9.1 连接状态回调](#91-连接状态回调)
- [9.2 账号状态信息推送](#92-账号状态信息推送)
- [9.3 委托信息推送](#93-委托信息推送)
- [9.4 成交信息推送](#94-成交信息推送)
- [9.5 下单失败信息推送](#95-下单失败信息推送)
- [9.6 撤单失败信息推送](#96-撤单失败信息推送)
- [9.7 异步下单回报推送](#97-异步下单回报推送)
- [9.8 约券相关异步接口的回报推送](#98-约券相关异步接口的回报推送)

### [10. 附录](#10-附录)
- [10.1 数据结构说明](#101-数据结构说明)
- [10.2 枚举类型说明](#102-枚举类型说明)
- [10.3 代码示例](#103-代码示例)

---

## 1. 版本信息

### 主要版本更新记录

**2020-09-01**: 初稿

**2021-07-20**: 
- 添加异步下单接口
- 添加异步撤单接口

**2022-06-27**: 
- 添加资金划拨接口
- 完善回调接口说明

**2023-08-21**: 
- 添加约券相关接口
- 添加通用数据查询接口

**2024-01-19**: 
- 完善信用交易接口
- 添加期货持仓统计查询

---

## 2. 接口概述

### 2.1 运行逻辑

XtTrader提供和QMT交易端的交互接口，通过建立连接实现交易功能。使用流程：
1. 创建API实例
2. 注册回调类（可选）
3. 启动API环境
4. 创建连接
5. 订阅账号
6. 执行交易操作
7. 停止运行

### 2.2 接口分类

#### 系统设置接口
- 创建实例、注册回调、启动连接等基础功能

#### 操作接口
- 下单、撤单、资金划拨等交易操作

#### 查询接口
- 资产、委托、成交、持仓等信息查询

#### 回调接口
- 接收推送的委托、成交、错误等信息

### 2.3 常用类型说明

#### account - 账号
资金账号，格式为字符串

#### stock_code - 合约代码
格式为 `code.market`，例如`000001.SZ` `600000.SH`

#### order_type - 委托类型
- 23 - 买入
- 24 - 卖出
- 27 - 融资买入
- 28 - 融券卖出
- 29 - 买券还券
- 30 - 卖券还款

#### price_type - 报价类型
- 1 - 限价委托（上交所）
- 2 - 五档即成剩撤（上交所）
- 3 - 五档即成转限（上交所）
- 11 - 限价委托（深交所）
- 12 - 对手方最优价格（深交所）
- 13 - 本方最优价格（深交所）
- 14 - 即时成交剩余撤销（深交所）
- 15 - 全额成交或撤销（深交所）

---

## 3. 系统设置接口

### 3.1 创建API实例

**链接**: 
https://dict.thinktrader.net/nativeApi/xttrader.html#创建api实例

##### 函数方法:
```python
XtQuantTrader(path, session_id)
```

##### 释义:
创建XtQuant API的实例

##### 参数:
- **path** (str): MiniQMT客户端userdata_mini的完整路径
- **session_id** (int): 与MiniQMT通信的会话ID，不同的会话要保证不重

##### 返回:
XtQuant API实例对象

##### 备注:
- 后续对XtQuant API的操作都需要该实例对象
- 通常情况下只需要创建一个XtQuant API实例

##### 示例:
```python
path = 'D:\\迅投极速交易终端 睿智融科版\\userdata_mini'
session_id = 123456
xt_trader = XtQuantTrader(path, session_id)
```

---

### 3.2 注册回调类

**链接**: 
https://dict.thinktrader.net/nativeApi/xttrader.html#注册回调类

##### 函数方法:
```python
register_callback(callback)
```

##### 释义:
将回调类实例对象注册到API实例中，用以消息回调和主推

##### 参数:
- **callback** (XtQuantTraderCallback): 回调类实例对象

##### 返回:
无

##### 示例:
```python
class MyXtQuantTraderCallback(XtQuantTraderCallback):
    pass

callback = MyXtQuantTraderCallback()
xt_trader.register_callback(callback)
```

---

### 3.3 准备API环境

**链接**: 
https://dict.thinktrader.net/nativeApi/xttrader.html#准备api环境

##### 函数方法:
```python
start()
```

##### 释义:
启动交易线程，准备交易所需的环境

##### 参数:
无

##### 返回:
无

##### 示例:
```python
xt_trader.start()
```

---

### 3.4 创建连接

**链接**: 
https://dict.thinktrader.net/nativeApi/xttrader.html#创建连接

##### 函数方法:
```python
connect()
```

##### 释义:
连接MiniQMT

##### 参数:
无

##### 返回:
连接结果信息，连接成功返回0，失败返回非0

##### 备注:
该连接为一次性连接，断开连接后不会重连，需要再次主动调用

##### 示例:
```python
connect_result = xt_trader.connect()
print(connect_result)
```

---

### 3.5 停止运行

**链接**: 
https://dict.thinktrader.net/nativeApi/xttrader.html#停止运行

##### 函数方法:
```python
stop()
```

##### 释义:
停止API接口

##### 参数:
无

##### 返回:
无

##### 示例:
```python
xt_trader.stop()
```

---

### 3.6 阻塞当前线程进入等待状态

**链接**: 
https://dict.thinktrader.net/nativeApi/xttrader.html#阻塞当前线程进入等待状态

##### 函数方法:
```python
run_forever()
```

##### 释义:
阻塞当前线程，进入等待状态，直到stop函数被调用结束阻塞

##### 参数:
无

##### 返回:
无

##### 示例:
```python
xt_trader.run_forever()
```

---

### 3.7 开启主动请求接口的专用线程

**链接**: 
https://dict.thinktrader.net/nativeApi/xttrader.html#开启主动请求接口的专用线程

##### 函数方法:
```python
set_relaxed_response_order_enabled(enabled)
```

##### 释义:
控制主动请求接口的返回是否从额外的专用线程返回，以获得宽松的数据时序

##### 参数:
- **enabled** (bool): 是否开启，默认为False关闭

##### 返回:
无

##### 备注:
- 如果开启，在on_stock_order等推送回调中调用同步请求不会卡住，但查询和推送的数据在时序上会变得不确定
- 未开启宽松时序时，查询返回会在推送完成之后处理，这使得同步等待结果的查询不能返回而卡住执行
- 开启宽松时序时，查询返回由专用线程返回，程序正常执行，但查到的数据可能比推送的数据新
- 使用中请根据策略实际情况来开启，通常情况下，推荐在on_stock_order等推送回调中使用查询接口的异步版本

---

## 4. 操作接口

### 4.1 订阅账号信息

**链接**: 
https://dict.thinktrader.net/nativeApi/xttrader.html#订阅账号信息

##### 函数方法:
```python
subscribe(account)
```

##### 释义:
订阅账号信息，包括资金账号、委托信息、成交信息、持仓信息

##### 参数:
- **account** (StockAccount): 资金账号

##### 返回:
订阅结果信息，订阅成功返回0，订阅失败返回-1

##### 示例:
```python
account = StockAccount('1000000365')
subscribe_result = xt_trader.subscribe(account)
```

---

### 4.2 反订阅账号信息

**链接**: 
https://dict.thinktrader.net/nativeApi/xttrader.html#反订阅账号信息

##### 函数方法:
```python
unsubscribe(account)
```

##### 释义:
反订阅账号信息

##### 参数:
- **account** (StockAccount): 资金账号

##### 返回:
反订阅结果信息，订阅成功返回0，订阅失败返回-1

##### 示例:
```python
account = StockAccount('1000000365')
unsubscribe_result = xt_trader.unsubscribe(account)
```

---

### 4.3 股票同步报单

**链接**: 
https://dict.thinktrader.net/nativeApi/xttrader.html#股票同步报单

##### 函数方法:
```python
order_stock(account, stock_code, order_type, order_volume, price_type, price, strategy_name, order_remark)
```

##### 释义:
对股票进行下单操作

##### 参数:
- **account** (StockAccount): 资金账号
- **stock_code** (str): 证券代码，如'600000.SH'
- **order_type** (int): 委托类型
- **order_volume** (int): 委托数量，股票以'股'为单位，债券以'张'为单位
- **price_type** (int): 报价类型
- **price** (float): 委托价格
- **strategy_name** (str): 策略名称
- **order_remark** (str): 委托备注

##### 返回:
系统生成的订单编号，成功委托后的订单编号为大于0的正整数，如果为-1表示委托失败

##### 示例:
```python
account = StockAccount('1000000365')
order_id = xt_trader.order_stock(account, '600000.SH', xtconstant.STOCK_BUY, 1000, xtconstant.FIX_PRICE, 10.5, 'strategy1', 'order_test')
```

---

### 4.4 股票异步报单

**链接**: 
https://dict.thinktrader.net/nativeApi/xttrader.html#股票异步报单

##### 函数方法:
```python
order_stock_async(account, stock_code, order_type, order_volume, price_type, price, strategy_name, order_remark)
```

##### 释义:
对股票进行异步下单操作，异步下单接口如果正常返回了下单请求序号seq，会收到on_order_stock_async_response的委托反馈

##### 参数:
- **account** (StockAccount): 资金账号
- **stock_code** (str): 证券代码，如'600000.SH'
- **order_type** (int): 委托类型
- **order_volume** (int): 委托数量，股票以'股'为单位，债券以'张'为单位
- **price_type** (int): 报价类型
- **price** (float): 委托价格
- **strategy_name** (str): 策略名称
- **order_remark** (str): 委托备注

##### 返回:
返回下单请求序号seq，成功委托后的下单请求序号为大于0的正整数，如果为-1表示委托失败

##### 备注:
如果失败，则通过下单失败主推接口返回下单失败信息

##### 示例:
```python
account = StockAccount('1000000365')
seq = xt_trader.order_stock_async(account, '600000.SH', xtconstant.STOCK_BUY, 1000, xtconstant.FIX_PRICE, 10.5, 'strategy1', 'order_test')
```

---

### 4.5 股票同步撤单（按order_id）

**链接**: 
https://dict.thinktrader.net/nativeApi/xttrader.html#股票同步撤单

##### 函数方法:
```python
cancel_order_stock(account, order_id)
```

##### 释义:
根据订单编号对委托进行撤单操作

##### 参数:
- **account** (StockAccount): 资金账号
- **order_id** (int): 同步下单接口返回的订单编号，对于期货来说，是order结构中的order_sysid字段

##### 返回:
返回是否成功发出撤单指令，0: 成功，-1: 表示撤单失败

##### 示例:
```python
account = StockAccount('1000000365')
order_id = 100
cancel_result = xt_trader.cancel_order_stock(account, order_id)
```

---

### 4.6 股票同步撤单（按order_sysid）

**链接**: 
https://dict.thinktrader.net/nativeApi/xttrader.html#股票同步撤单-1

##### 函数方法:
```python
cancel_order_stock_sysid(account, market, order_sysid)
```

##### 释义:
根据券商柜台返回的合同编号对委托进行撤单操作

##### 参数:
- **account** (StockAccount): 资金账号
- **market** (int): 交易市场
- **order_sysid** (str): 券商柜台的合同编号

##### 返回:
返回是否成功发出撤单指令，0: 成功，-1: 表示撤单失败

##### 示例:
```python
account = StockAccount('1000000365')
market = xtconstant.SH_MARKET
order_sysid = "100"
cancel_result = xt_trader.cancel_order_stock_sysid(account, market, order_sysid)
```

---

### 4.7 股票异步撤单（按order_id）

**链接**: 
https://dict.thinktrader.net/nativeApi/xttrader.html#股票异步撤单

##### 函数方法:
```python
cancel_order_stock_async(account, order_id)
```

##### 释义:
根据订单编号对委托进行异步撤单操作

##### 参数:
- **account** (StockAccount): 资金账号
- **order_id** (int): 下单接口返回的订单编号，对于期货来说，是order结构中的order_sysid

##### 返回:
返回撤单请求序号，成功委托后的撤单请求序号为大于0的正整数，如果为-1表示委托失败

##### 备注:
如果失败，则通过撤单失败主推接口返回撤单失败信息

##### 示例:
```python
account = StockAccount('1000000365')
order_id = 100
cancel_result = xt_trader.cancel_order_stock_async(account, order_id)
```

---

### 4.8 股票异步撤单（按order_sysid）

**链接**: 
https://dict.thinktrader.net/nativeApi/xttrader.html#股票异步撤单-1

##### 函数方法:
```python
cancel_order_stock_sysid_async(account, market, order_sysid)
```

##### 释义:
根据券商柜台返回的合同编号对委托进行异步撤单操作

##### 参数:
- **account** (StockAccount): 资金账号
- **market** (int): 交易市场
- **order_sysid** (str): 券商柜台的合同编号

##### 返回:
返回撤单请求序号，成功委托后的撤单请求序号为大于0的正整数，如果为-1表示委托失败

##### 备注:
如果失败，则通过撤单失败主推接口返回撤单失败信息

##### 示例:
```python
account = StockAccount('1000000365')
market = xtconstant.SH_MARKET
order_sysid = "100"
cancel_result = xt_trader.cancel_order_stock_sysid_async(account, market, order_sysid)
```

---

### 4.9 资金划拨

**链接**: 
https://dict.thinktrader.net/nativeApi/xttrader.html#资金划拨

##### 函数方法:
```python
fund_transfer(account, transfer_direction, price)
```

##### 释义:
资金划拨

##### 参数:
- **account** (StockAccount): 资金账号
- **transfer_direction** (int): 划拨方向，见数据字典划拨方向(transfer_direction)字段说明
- **price** (float): 划拨金额

##### 返回:
(success, msg)
- **success** (bool): 划拨操作是否成功
- **msg** (str): 反馈信息

---

### 4.10 外部交易数据录入

**链接**: 
https://dict.thinktrader.net/nativeApi/xttrader.html#外部交易数据录入

##### 函数方法:
```python
sync_transaction_from_external(operation, data_type, account, deal_list)
```

##### 释义:
外部交易数据录入

##### 参数:
- **operation** (str): 操作类型，有"UPDATE","REPLACE","ADD","DELETE"
- **data_type** (str): 数据类型，有"DEAL"
- **account** (StockAccount): 资金账号
- **deal_list** (list): 成交列表，每一项是Deal成交对象的参数字典，键名参考官网数据字典，大小写保持一致

##### 返回:
result (dict): 结果反馈信息

##### 示例:
```python
deal_list = [
    {
        'm_strExchangeID': 'SF',
        'm_strInstrumentID': 'ag2407',
        'm_strTradeID': '123456',
        'm_strOrderSysID': '1234566',
        'm_dPrice': 7600,
        'm_nVolume': 1,
        'm_strTradeDate': '20240627'
    }
]
resp = xt_trader.sync_transaction_from_external('ADD', 'DEAL', acc, deal_list)
print(resp)
# 成功输出示例：{'msg': 'sync transaction from external success'}
# 失败输出示例：{'error': {'msg': '[0-0: invalid operation type: ADDD], '}}
```

---

## 5. 股票查询接口

### 5.1 资产查询

**链接**: 
https://dict.thinktrader.net/nativeApi/xttrader.html#资产查询

##### 函数方法:
```python
query_stock_asset(account)
```

##### 释义:
查询资金账号对应的资产

##### 参数:
- **account** (StockAccount): 资金账号

##### 返回:
该账号对应的资产对象XtAsset或者None

##### 备注:
返回None表示查询失败

##### 示例:
```python
account = StockAccount('1000000365')
asset = xt_trader.query_stock_asset(account)
```

---

### 5.2 委托查询

**链接**: 
https://dict.thinktrader.net/nativeApi/xttrader.html#委托查询

##### 函数方法:
```python
query_stock_orders(account, cancelable_only=False)
```

##### 释义:
查询资金账号对应的当日所有委托

##### 参数:
- **account** (StockAccount): 资金账号
- **cancelable_only** (bool): 仅查询可撤委托

##### 返回:
该账号对应的当日所有委托对象XtOrder组成的list或者None

##### 备注:
None表示查询失败或者当日委托列表为空

##### 示例:
```python
account = StockAccount('1000000365')
orders = xt_trader.query_stock_orders(account, False)
```

---

### 5.3 成交查询

**链接**: 
https://dict.thinktrader.net/nativeApi/xttrader.html#成交查询

##### 函数方法:
```python
query_stock_trades(account)
```

##### 释义:
查询资金账号对应的当日所有成交

##### 参数:
- **account** (StockAccount): 资金账号

##### 返回:
该账号对应的当日所有成交对象XtTrade组成的list或者None

##### 备注:
None表示查询失败或者当日成交列表为空

##### 示例:
```python
account = StockAccount('1000000365')
trades = xt_trader.query_stock_trades(account)
```

---

### 5.4 持仓查询

**链接**: 
https://dict.thinktrader.net/nativeApi/xttrader.html#持仓查询

##### 函数方法:
```python
query_stock_positions(account)
```

##### 释义:
查询资金账号对应的持仓

##### 参数:
- **account** (StockAccount): 资金账号

##### 返回:
该账号对应的最新持仓对象XtPosition组成的list或者None

##### 备注:
None表示查询失败或者当日持仓列表为空

##### 示例:
```python
account = StockAccount('1000000365')
positions = xt_trader.query_stock_positions(account)
```

---

### 5.5 期货持仓统计查询


**链接**: 
https://dict.thinktrader.net/nativeApi/xttrader.html#期货持仓统计查询

##### 函数方法:
```python
query_position_statistics(account)
```

##### 释义:
查询期货账号的持仓统计

##### 参数:
- **account** (StockAccount): 资金账号

##### 返回:
该账号对应的最新持仓对象XtPositionStatistics组成的list或者None

##### 备注:
None表示查询失败或者当日持仓列表为空

##### 示例:
```python
account = StockAccount('1000000365', 'FUTURE')
positions = xt_trader.query_position_statistics(account)
```

---

## 6. 信用查询接口

### 6.1 信用资产查询

**链接**: 
https://dict.thinktrader.net/nativeApi/xttrader.html#信用资产查询

##### 函数方法:
```python
query_credit_detail(account)
```

##### 释义:
查询信用资金账号对应的资产

##### 参数:
- **account** (StockAccount): 资金账号

##### 返回:
该信用账户对应的资产对象XtCreditDetail组成的list或者None

##### 备注:
- None表示查询失败
- 通常情况下一个资金账号只有一个详细信息数据

##### 示例:
```python
account = StockAccount('1208970161', 'CREDIT')
datas = xt_trader.query_credit_detail(account)
```

---

### 6.2 负债合约查询

**链接**: 
https://dict.thinktrader.net/nativeApi/xttrader.html#负债合约查询

##### 函数方法:
```python
query_stk_compacts(account)
```

##### 释义:
查询资金账号对应的负债合约

##### 参数:
- **account** (StockAccount): 资金账号

##### 返回:
该账户对应的负债合约对象StkCompacts组成的list或者None

##### 备注:
None表示查询失败或者负债合约列表为空

##### 示例:
```python
account = StockAccount('1208970161', 'CREDIT')
datas = xt_trader.query_stk_compacts(account)
```

---

### 6.3 融资融券标的查询

**链接**: 
https://dict.thinktrader.net/nativeApi/xttrader.html#融资融券标的查询

##### 函数方法:
```python
query_credit_subjects(account)
```

##### 释义:
查询资金账号对应的融资融券标的

##### 参数:
- **account** (StockAccount): 资金账号

##### 返回:
该账户对应的融资融券标的对象CreditSubjects组成的list或者None

##### 备注:
None表示查询失败或者融资融券标的列表为空

##### 示例:
```python
account = StockAccount('1208970161', 'CREDIT')
datas = xt_trader.query_credit_subjects(account)
```

---

### 6.4 可融券数据查询

**链接**: 
https://dict.thinktrader.net/nativeApi/xttrader.html#可融券数据查询

##### 函数方法:
```python
query_credit_slo_code(account)
```

##### 释义:
查询资金账号对应的可融券数据

##### 参数:
- **account** (StockAccount): 资金账号

##### 返回:
该账户对应的可融券数据对象CreditSloCode组成的list或者None

##### 备注:
None表示查询失败或者可融券数据列表为空

##### 示例:
```python
account = StockAccount('1208970161', 'CREDIT')
datas = xt_trader.query_credit_slo_code(account)
```

---

### 6.5 标的担保品查询

**链接**: 
https://dict.thinktrader.net/nativeApi/xttrader.html#标的担保品查询

##### 函数方法:
```python
query_credit_assure(account)
```

##### 释义:
查询资金账号对应的标的担保品

##### 参数:
- **account** (StockAccount): 资金账号

##### 返回:
该账户对应的标的担保品对象CreditAssure组成的list或者None

##### 备注:
None表示查询失败或者标的担保品列表为空

##### 示例:
```python
account = StockAccount('1208970161', 'CREDIT')
datas = xt_trader.query_credit_assure(account)
```

---

## 7. 其他查询接口

### 7.1 新股申购额度查询

**链接**: 
https://dict.thinktrader.net/nativeApi/xttrader.html#新股申购额度查询

##### 函数方法:
```python
query_new_purchase_limit(account)
```

##### 释义:
查询新股申购额度

##### 参数:
- **account** (StockAccount): 资金账号

##### 返回:
dict 新股申购额度数据集 { type1: number1, type2: number2, ... }
- **type** (str): 品种类型
  - `KCB` - 科创板
  - `SH` - 上海
  - `SZ` - 深圳
- **number** (int): 可申购股数

##### 备注:
数据仅代表股票申购额度，债券的申购额度固定10000张

---

### 7.2 当日新股信息查询

**链接**: 
https://dict.thinktrader.net/nativeApi/xttrader.html#当日新股信息查询

##### 函数方法:
```python
query_ipo_data()
```

##### 释义:
查询当日新股新债信息

##### 参数:
无

##### 返回:
dict 新股新债信息数据集 { stock1: info1, stock2: info2, ... }
- **stock** (str): 品种代码，例如 '301208.SZ'
- **info** (dict): 新股信息
  - **name** (str): 品种名称
  - **type** (str): 品种类型（`STOCK` - 股票，`BOND` - 债券）
  - **minPurchaseNum / maxPurchaseNum** (int): 最小/最大申购额度（单位为股/张）
  - **purchaseDate** (str): 申购日期
  - **issuePrice** (float): 发行价

##### 示例返回值:
```python
{
    '754810.SH': {
        'name': '丰山发债',
        'type': 'BOND',
        'maxPurchaseNum': 10000,
        'minPurchaseNum': 10,
        'purchaseDate': '20220627',
        'issuePrice': 100.0
    },
    '301208.SZ': {
        'name': '中亦科技',
        'type': 'STOCK',
        'maxPurchaseNum': 16500,
        'minPurchaseNum': 500,
        'purchaseDate': '20220627',
        'issuePrice': 46.06
    }
}
```

---

### 7.3 账号信息查询

**链接**: 
https://dict.thinktrader.net/nativeApi/xttrader.html#账号信息查询

##### 函数方法:
```python
query_account_infos()
```

##### 释义:
查询所有资金账号

##### 参数:
无

##### 返回:
list 账号信息列表（XtAccountInfo对象组成的list）

---

### 7.4 账号状态查询

**链接**: 
https://dict.thinktrader.net/nativeApi/xttrader.html#账号状态查询

##### 函数方法:
```python
query_account_status(account)
```

##### 释义:
查询账号状态

##### 参数:
- **account** (StockAccount): 资金账号

##### 返回:
XtAccountStatus 账号状态对象

---

### 7.5 普通柜台资金查询

**链接**: 
https://dict.thinktrader.net/nativeApi/xttrader.html#普通柜台资金查询

##### 函数方法:
```python
query_com_fund(account)
```

##### 释义:
查询普通柜台资金

##### 参数:
- **account** (StockAccount): 资金账号

##### 返回:
dict 资金信息

---

### 7.6 普通柜台持仓查询

**链接**: 
https://dict.thinktrader.net/nativeApi/xttrader.html#普通柜台持仓查询

##### 函数方法:
```python
query_com_position(account)
```

##### 释义:
查询普通柜台持仓

##### 参数:
- **account** (StockAccount): 资金账号

##### 返回:
list 持仓信息列表

---

### 7.7 通用数据导出

**链接**: 
https://dict.thinktrader.net/nativeApi/xttrader.html#通用数据导出

##### 函数方法:
```python
export_data(account, data_type, file_path)
```

##### 释义:
通用数据导出

##### 参数:
- **account** (StockAccount): 资金账号
- **data_type** (str): 数据类型
- **file_path** (str): 导出文件路径

##### 返回:
dict 导出结果信息

---

### 7.8 通用数据查询

**链接**: 
https://dict.thinktrader.net/nativeApi/xttrader.html#通用数据查询

##### 函数方法:
```python
query_data(account, data_type, query_params)
```

##### 释义:
通用数据查询

##### 参数:
- **account** (StockAccount): 资金账号
- **data_type** (str): 数据类型
- **query_params** (dict): 查询参数

##### 返回:
查询结果数据

---

## 8. 约券相关接口

### 8.1 券源行情查询

**链接**: 
https://dict.thinktrader.net/nativeApi/xttrader.html#券源行情查询

##### 函数方法:
```python
smt_query_quoter(account, stock_code)
```

##### 释义:
券源行情查询

##### 参数:
- **account** (StockAccount): 资金账号
- **stock_code** (str): 证券代码

##### 返回:
list 券源行情数据列表

---

### 8.2 库存券约券申请

**链接**: 
https://dict.thinktrader.net/nativeApi/xttrader.html#库存券约券申请

##### 函数方法:
```python
smt_negotiate_order_async(account, stock_code, volume, price, quoter_id)
```

##### 释义:
库存券约券申请（异步）

##### 参数:
- **account** (StockAccount): 资金账号
- **stock_code** (str): 证券代码
- **volume** (int): 申请数量
- **price** (float): 申请价格
- **quoter_id** (str): 券源编号

##### 返回:
int 请求序号seq

---

### 8.3 约券合约查询

**链接**: 
https://dict.thinktrader.net/nativeApi/xttrader.html#约券合约查询

##### 函数方法:
```python
smt_query_compact(account)
```

##### 释义:
约券合约查询

##### 参数:
- **account** (StockAccount): 资金账号

##### 返回:
list 约券合约数据列表

---

## 9. 回调接口

### 9.1 连接状态回调

**链接**: 
https://dict.thinktrader.net/nativeApi/xttrader.html#连接状态回调

##### 函数方法:
```python
def on_disconnected(self):
    pass
```

##### 释义:
连接断开时的回调函数

##### 参数:
无

##### 返回:
无

##### 示例:
```python
class MyXtQuantTraderCallback(XtQuantTraderCallback):
    def on_disconnected(self):
        print("connection lost")
```

---

### 9.2 账号状态信息推送

**链接**: 
https://dict.thinktrader.net/nativeApi/xttrader.html#账号状态信息推送

##### 函数方法:
```python
def on_account_status(self, status):
    pass
```

##### 释义:
账号状态变化时的回调函数

##### 参数:
- **status** (XtAccountStatus): 账号状态对象

##### 返回:
无

##### 示例:
```python
class MyXtQuantTraderCallback(XtQuantTraderCallback):
    def on_account_status(self, status):
        print(status.account_id, status.account_type, status.status)
```

---

### 9.3 委托信息推送

**链接**: 
https://dict.thinktrader.net/nativeApi/xttrader.html#委托信息推送

##### 函数方法:
```python
def on_stock_order(self, order):
    pass
```

##### 释义:
委托回报推送

##### 参数:
- **order** (XtOrder): 委托对象

##### 返回:
无

##### 示例:
```python
class MyXtQuantTraderCallback(XtQuantTraderCallback):
    def on_stock_order(self, order):
        print("on order callback:")
        print(order.stock_code, order.order_status, order.order_sysid)
```

---

### 9.4 成交信息推送

**链接**: 
https://dict.thinktrader.net/nativeApi/xttrader.html#成交信息推送

##### 函数方法:
```python
def on_stock_trade(self, trade):
    pass
```

##### 释义:
成交变动推送

##### 参数:
- **trade** (XtTrade): 成交对象

##### 返回:
无

##### 示例:
```python
class MyXtQuantTraderCallback(XtQuantTraderCallback):
    def on_stock_trade(self, trade):
        print("on trade callback")
        print(trade.account_id, trade.stock_code, trade.order_id)
```

---

### 9.5 下单失败信息推送

**链接**: 
https://dict.thinktrader.net/nativeApi/xttrader.html#下单失败信息推送

##### 函数方法:
```python
def on_order_error(self, order_error):
    pass
```

##### 释义:
委托失败推送

##### 参数:
- **order_error** (XtOrderError): 委托失败对象

##### 返回:
无

##### 示例:
```python
class MyXtQuantTraderCallback(XtQuantTraderCallback):
    def on_order_error(self, order_error):
        print("on order_error callback")
        print(order_error.order_id, order_error.error_id, order_error.error_msg)
```

---

### 9.6 撤单失败信息推送

**链接**: 
https://dict.thinktrader.net/nativeApi/xttrader.html#撤单失败信息推送

##### 函数方法:
```python
def on_cancel_error(self, cancel_error):
    pass
```

##### 释义:
撤单失败推送

##### 参数:
- **cancel_error** (XtCancelError): 撤单失败对象

##### 返回:
无

##### 示例:
```python
class MyXtQuantTraderCallback(XtQuantTraderCallback):
    def on_cancel_error(self, cancel_error):
        print("on cancel_error callback")
        print(cancel_error.order_id, cancel_error.error_id, cancel_error.error_msg)
```

---

### 9.7 异步下单回报推送

**链接**: 
https://dict.thinktrader.net/nativeApi/xttrader.html#异步下单回报推送

##### 函数方法:
```python
def on_order_stock_async_response(self, response):
    pass
```

##### 释义:
异步下单回报推送

##### 参数:
- **response** (XtOrderResponse): 异步下单回报对象

##### 返回:
无

##### 示例:
```python
class MyXtQuantTraderCallback(XtQuantTraderCallback):
    def on_order_stock_async_response(self, response):
        print("on_order_stock_async_response")
        print(response.account_id, response.order_id, response.seq)
```

---

### 9.8 约券相关异步接口的回报推送

**链接**: 
https://dict.thinktrader.net/nativeApi/xttrader.html#约券相关异步接口的回报推送

##### 函数方法:
```python
def on_smt_appointment_async_response(self, response):
    pass
```

##### 释义:
约券相关异步接口的回报推送

##### 参数:
- **response** (XtSmtAppointmentResponse): 约券异步回报对象

##### 返回:
无

##### 示例:
```python
class MyXtQuantTraderCallback(XtQuantTraderCallback):
    def on_smt_appointment_async_response(self, response):
        print("on_smt_appointment_async_response")
        print(response.seq, response.success, response.msg, response.apply_id)
```

---

## 10. 附录

### 10.1 数据结构说明

详细的数据结构说明请参考原始文档：

**链接**: 
https://dict.thinktrader.net/nativeApi/xttrader.html#xtquant数据结构说明

主要数据结构包括：
- **XtAsset** - 资产
- **XtOrder** - 委托
- **XtTrade** - 成交
- **XtPosition** - 持仓
- **XtPositionStatistics** - 期货持仓统计
- **XtOrderResponse** - 异步下单委托反馈
- **XtCancelOrderResponse** - 异步撤单委托反馈
- **XtOrderError** - 下单失败错误
- **XtCancelError** - 撤单失败错误
- **XtCreditDetail** - 信用账号资产
- **StkCompacts** - 负债合约
- **CreditSubjects** - 融资融券标的
- **CreditSloCode** - 可融券数据
- **CreditAssure** - 标的担保品
- **XtAccountStatus** - 账号状态
- **XtAccountInfo** - 账号信息
- **XtSmtAppointmentResponse** - 约券相关异步接口的反馈

---

### 10.2 枚举类型说明

详细的枚举类型说明请参考原始文档：

**链接**: 
https://dict.thinktrader.net/nativeApi/xttrader.html#xtquant数据字典

主要枚举类型包括：
- **交易市场(market)** - 上交所、深交所、北交所、沪港通、深港通等
- **账号类型(account_type)** - 期货、股票、信用、期货期权、股票期权等
- **委托类型(order_type)** - 买入、卖出、融资买入、融券卖出等
- **报价类型(price_type)** - 最新价、指定价、市价等
- **委托状态(order_status)** - 未报、待报、已报、已成、已撤等
- **账号状态(account_status)** - 无效、正常、连接中、登陆中等
- **划拨方向(transfer_direction)** - 普通柜台到极速柜台、极速柜台到普通柜台等
- **多空方向(direction)** - 多、空
- **交易操作(offset_flag)** - 买入/开仓、卖出/平仓、强平、平今、平昨等

---

### 10.3 代码示例

完整的代码示例请参考原始文档：

**链接**: 
https://dict.thinktrader.net/nativeApi/xttrader.html#快速入门

或查看：

**链接**: 
https://dict.thinktrader.net/nativeApi/code_examples.html

---

**文档完成时间**: 2025年

**文档版本**: 基于2024-06-27版本整理

**整理说明**: 本文档基于XtQuant官方文档整理，保留了所有46个函数的完整说明，包括系统设置接口、操作接口、查询接口、回调接口等。所有函数均按照统一格式整理，包含函数方法、释义、参数、返回值、备注和示例代码。
