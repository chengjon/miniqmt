# XtQuant 代码示例

本目录包含17个完整的XtQuant代码示例，涵盖行情数据获取和交易操作的各个方面。

## 📋 目录

### 一、行情示例 (1-9)

| 示例 | 文件名 | 说明 |
|------|--------|------|
| 0 | `example_00_config_usage.py` | **配置文件使用** - 展示如何从 .env 加载配置 |
| 1 | `example_01_basic_quote.py` | 获取行情示例 - 新手入门，展示下载历史数据、订阅实时行情、使用回调函数 |
| 2 | `example_02_vip_connection.py` | 连接VIP服务器 - 使用token连接VIP服务器，设置连接池，开启K线全推 |
| 3 | `example_03_specific_server.py` | 连接指定服务器 - 连接指定的行情服务器，监听连接状态 |
| 4 | `example_04_init_market_range.py` | 指定初始化行情连接范围 - 限定行情站点优选范围，指定市场列表 |
| 5 | `example_05_subscribe_full_tick.py` | 订阅全推数据/下载历史数据 - 获取全推数据，下载历史数据，订阅最新行情 |
| 6 | `example_06_counter_price.py` | 获取对手价 - 获取买一价/卖一价作为对手价，处理涨跌停情况 |
| 7 | `example_07_dividend_adjustment.py` | 复权计算方式 - 前复权、后复权、等比前复权、等比后复权的计算方法 |
| 8 | `example_08_option_to_futures.py` | 期权转期货合约 - 根据商品期货期权代码获取对应的期货合约代码 |
| 9 | `example_09_index_to_futures.py` | 指数转期货合约 - 根据指数代码返回对应的期货合约列表 |

### 二、交易示例 (10-17)

| 示例 | 文件名 | 说明 |
|------|--------|------|
| 10 | `example_10_simple_trading.py` | 简单买卖各一笔 - 基本的买卖操作流程（需手动修改配置） |
| 10B | `example_10_simple_trading_with_config.py` | **简单买卖各一笔（配置文件版）** - 从 .env 读取配置 |
| 11 | `example_11_single_stock_subscription.py` | 单股订阅实盘 - 订阅单个或多个股票，根据行情变化交易 |
| 12 | `example_12_whole_market_subscription.py` | 全推订阅实盘 - 订阅全市场行情，批量处理交易信号 |
| 13 | `example_13_scheduled_trading.py` | 定时判断实盘 - 使用定时循环判断方式进行交易 |
| 14 | `example_14_reconnection.py` | 交易接口重连 - 处理交易连接断开时的重连逻辑 |
| 15 | `example_15_session_range.py` | 指定session id范围连接 - 在指定session范围内重试连接 |
| 16 | `example_16_credit_repayment.py` | 信用账号执行还款 - 信用账户现金还款操作 |
| 17 | `example_17_async_order_cancel.py` | 下单后通过回调撤单 - 异步下单委托和撤单的完整流程 |

## ⚠️ 重要提示

### 交易风险警告

所有交易示例（10-17）涉及真实交易操作，使用前请注意：

1. **充分理解代码逻辑** - 确保完全理解每一行代码的作用
2. **先在模拟环境测试** - 建议先在模拟账户中充分测试
3. **实盘操作需谨慎** - 交易有风险，投资需谨慎
4. **仅供学习参考** - 本示例不构成投资建议，不对任何损失负责

### 配置要求

**推荐方式：使用配置文件**

在项目根目录的 `.env` 文件中配置：

```env
# MiniQMT路径
MINI_QMT_PATH=D:\qmt\投研\迅投极速交易终端睿智融科版\userdata

# 交易账号配置
ACCOUNT_ID=你的账号
ACCOUNT_TYPE=STOCK

# VIP Token（可选）
VIP_TOKEN=你的token
```

**传统方式：修改代码**

如果不使用配置文件，需要在代码中修改以下参数：

#### 1. 客户端路径 (path)

```python
# 券商端
path = r'D:\qmt\迅投极速交易终端\userdata_mini'

# 投研端
path = r'D:\qmt\迅投极速交易终端\userdata'
```

#### 2. 账号信息

```python
# 股票账号
acc = StockAccount('你的账号', 'STOCK')

# 信用账号
acc = StockAccount('你的账号', 'CREDIT')

# 期货账号
acc = StockAccount('你的账号', 'FUTURE')
```

#### 3. VIP Token (如需使用VIP服务)

```python
xtdc.set_token('你的token')
```

Token可以从投研用户中心获取：https://xuntou.net/#/userInfo

## 🚀 快速开始

### 0. 配置环境（推荐）

**使用配置文件方式（推荐）**：

1. 确保项目根目录有 `.env` 文件
2. 配置必要的参数：
   ```env
   MINI_QMT_PATH=D:\qmt\投研\迅投极速交易终端睿智融科版\userdata
   ACCOUNT_ID=你的账号
   ACCOUNT_TYPE=STOCK
   ```
3. 运行配置示例验证：
   ```bash
   python examples/example_00_config_usage.py
   ```

### 1. 行情示例入门

从示例1开始，这是最基础的行情获取示例：

```bash
python examples/example_01_basic_quote.py
```

### 2. 交易示例入门

**方式A：使用配置文件（推荐）**
```bash
python examples/example_10_simple_trading_with_config.py
```

**方式B：手动修改代码**
```bash
python examples/example_10_simple_trading.py
```

**注意**：
- 方式A从 `.env` 文件读取配置，无需修改代码
- 方式B需要在代码中修改路径和账号参数

## 📚 学习路径

### 初学者路径

1. **示例0** - 了解如何使用配置文件（推荐先看）
2. **示例1** - 了解基本的行情获取流程
3. **示例5** - 学习订阅和回调机制
4. **示例10B** - 理解基本的交易流程（使用配置文件）
5. **示例11** - 学习行情驱动的交易策略

### 进阶路径

1. **示例2-4** - 掌握不同的连接方式
2. **示例6-7** - 学习价格处理和复权计算
3. **示例12-13** - 实现更复杂的交易策略
4. **示例14-15** - 处理连接异常和重连

### 高级路径

1. **示例8-9** - 处理衍生品合约映射
2. **示例16** - 信用账户操作
3. **示例17** - 异步下单和撤单流程

## 🔧 常见问题

### Q1: 连接失败怎么办？

检查以下几点：
- 客户端路径是否正确
- 客户端是否正在运行
- session_id是否被占用
- 网络连接是否正常

### Q2: 如何避免重复下单？

参考示例11、12、13中的防重复下单逻辑：

```python
if stock not in bought_list:
    # 下单
    bought_list.append(stock)
```

### Q3: 如何处理连接断开？

参考示例14的重连处理逻辑：

```python
def on_disconnected(self):
    global xt_trader
    xt_trader = None
    # 触发重连逻辑
```

### Q4: session_id如何选择？

- 100以内的id保留
- 不同策略使用不同的session_id
- 建议使用时间戳：`int(time.time())`
- 或在指定范围内随机选择（参考示例15）

## 📖 相关文档

- [XtQuant官方文档](https://dict.thinktrader.net/nativeApi/code_examples.html)
- [数据字典](https://dict.thinktrader.net/nativeApi/data_dict.html)
- [API参考](https://dict.thinktrader.net/nativeApi/xttrader.html)

## 📝 许可声明

本示例代码整理自迅投知识库XtQuant完整代码示例，仅供学习和参考使用。

**免责声明**：
- 本示例代码不构成任何投资建议
- 使用本代码进行实盘交易的任何损失，作者和提供方不承担任何责任
- 交易有风险，投资需谨慎

---

**最后更新**: 2025-12-05
