# XtData 函数测试选择清单

请从以下分类中选择您想要测试的函数，我将为您逐一测试并提供详细的测试报告。

---

## 📊 一级分类：行情接口 (27个函数)

### 1.1 订阅相关 (6个) - ⏭️ 需要回调环境

- [ ] 1. `subscribe_quote()` - 订阅单股行情
- [ ] 2. `subscribe_whole_quote()` - 订阅全推行情
- [ ] 3. `unsubscribe_quote()` - 反订阅行情数据
- [ ] 4. `run()` - 阻塞线程接收行情回调
- [ ] 5. `subscribe_formula()` - 订阅模型（投研版）
- [ ] 6. `unsubscribe_formula()` - 反订阅模型（投研版）

### 1.2 数据获取 (6个) - ✅ 已测试5个

- [x] 7. `get_market_data()` - 获取行情数据（主要接口）✅
- [x] 8. `get_market_data_ex()` - 获取行情数据（扩展版本）✅
- [x] 9. `get_local_data()` - 获取本地行情数据 ✅
- [x] 10. `get_full_tick()` - 获取全推数据 ✅
- [x] 11. `get_divid_factors()` - 获取除权数据 ✅
- [ ] 12. `get_full_kline()` - 获取最新交易日k线数据 ❌ 投研版专属

### 1.3 数据下载 (6个) - ⏭️ 会阻塞程序

- [ ] 13. `download_history_data()` - 下载历史行情数据
- [ ] 14. `download_history_data2()` - 下载历史行情数据（批量版）
- [ ] 15. `download_history_contracts()` - 下载过期（退市）合约信息
- [ ] 16. `download_holiday_data()` - 节假日下载
- [ ] 17. `download_cb_data()` - 可转债基础信息下载
- [ ] 18. `download_etf_info()` - ETF申赎清单信息下载

### 1.4 模型相关 (3个) - ❌ 投研版专属

- [ ] 19. `call_formula()` - 调用模型
- [ ] 20. `call_formula_batch()` - 批量调用模型
- [ ] 21. `generate_index_data()` - 生成因子数据

### 1.5 其他查询 (6个) - 🔍 可测试

- [ ] 22. `get_holidays()` - 获取节假日数据 ⚠️ 需先下载
- [ ] 23. `get_trading_calendar()` - 获取交易日历 ❌ 投研版专属
- [ ] 24. `get_cb_info()` - 获取可转债基础信息 ⚠️ 需先下载
- [ ] 25. `get_ipo_info()` - 获取新股申购信息 ❌ 函数未实现
- [ ] 26. `get_period_list()` - 获取可用周期列表 ❌ 投研版专属
- [ ] 27. `get_etf_info()` - ETF申赎清单信息获取 ❌ 投研版专属

---

## 💰 二级分类：财务数据接口 (3个函数)

### 2.1 财务数据 (3个)

- [x] 28. `get_financial_data()` - 获取财务数据 ✅
- [ ] 29. `download_financial_data()` - 下载财务数据 ⏭️ 会阻塞
- [ ] 30. `download_financial_data2()` - 下载财务数据（批量版）⏭️ 会阻塞

---

## 📋 三级分类：基础行情信息 (14个函数)

### 3.1 合约信息 (3个) - ✅ 已全部测试

- [x] 31. `get_instrument_detail()` - 获取合约基础信息 ✅
- [x] 32. `get_instrument_type()` - 获取合约类型 ✅
- [x] 33. `get_trading_dates()` - 获取交易日列表 ✅

### 3.2 板块管理 (9个)

- [x] 34. `get_sector_list()` - 获取板块列表 ✅
- [x] 35. `get_stock_list_in_sector()` - 获取板块成分股列表 ✅
- [ ] 36. `download_sector_data()` - 下载板块分类信息 ⏭️ 会阻塞
- [ ] 37. `create_sector_folder()` - 创建板块目录节点 ⏭️ 管理类
- [ ] 38. `create_sector()` - 创建板块 ⏭️ 管理类
- [ ] 39. `add_sector()` - 添加自定义板块 ⏭️ 管理类
- [ ] 40. `remove_stock_from_sector()` - 移除板块成分股 ⏭️ 管理类
- [ ] 41. `remove_sector()` - 移除自定义板块 ⏭️ 管理类
- [ ] 42. `reset_sector()` - 重置板块 ⏭️ 管理类

### 3.3 指数相关 (2个)

- [ ] 43. `get_index_weight()` - 获取指数成分权重信息 ⚠️ 需先下载
- [ ] 44. `download_index_weight()` - 下载指数成分权重信息 ⏭️ 会阻塞

---

## 📡 四级分类：Level-2 行情接口 (5个函数)

### 4.1 Level-2 数据获取 (5个) - ❌ 需要Level-2权限

- [ ] 45. `get_l2_quote()` - 获取Level-2实时行情快照
- [ ] 46. `get_l2_order()` - 获取Level-2逐笔委托
- [ ] 47. `get_l2_transaction()` - 获取Level-2逐笔成交
- [ ] 48. `get_l2_quote_aux()` - 获取Level-2实时行情补充 ❌ 函数不存在
- [ ] 49. `get_l2_order_queue()` - 获取Level-2委买委卖一档委托队列 ❌ 函数不存在

---

## 📊 测试状态统计

| 状态 | 符号 | 数量 | 说明 |
|------|------|------|------|
| 已测试可用 | ✅ | 11 | 已完成测试，功能正常 |
| 部分支持 | ⚠️ | 3 | 需要先下载数据 |
| 不支持 | ❌ | 10 | MiniQMT不支持或函数不存在 |
| 未测试 | ⏭️ | 25 | 会阻塞或需要特殊环境 |
| **总计** | - | **49** | - |

---

## 🎯 推荐测试优先级

### 高优先级（建议测试）

这些函数不会阻塞，且可能在MiniQMT上可用：

1. ⚠️ `get_holidays()` - 获取节假日数据（需先下载）
2. ⚠️ `get_cb_info()` - 获取可转债基础信息（需先下载）
3. ⚠️ `get_index_weight()` - 获取指数成分权重信息（需先下载）

### 中优先级（可选测试）

这些函数会阻塞，但可以测试：

4. 📥 `download_history_data()` - 下载历史行情数据
5. 📥 `download_holiday_data()` - 节假日下载
6. 📥 `download_cb_data()` - 可转债基础信息下载
7. 📥 `download_index_weight()` - 下载指数成分权重信息
8. 📥 `download_sector_data()` - 下载板块分类信息

### 低优先级（不建议测试）

这些函数需要特殊环境或已知不可用：

- ❌ 投研版专属函数（6个）
- ❌ Level-2行情函数（5个）
- ⏭️ 订阅相关函数（需要回调环境）
- ⏭️ 板块管理函数（管理类，不影响数据获取）

---

## 📝 使用说明

### 如何选择要测试的函数？

1. **查看状态标记**：
   - ✅ = 已测试，无需重复
   - ⚠️ = 建议测试（可能需要先下载数据）
   - ❌ = 已知不可用，不建议测试
   - ⏭️ = 未测试，可以尝试

2. **根据您的需求选择**：
   - 需要节假日数据？测试 `get_holidays()` 和 `download_holiday_data()`
   - 需要可转债数据？测试 `get_cb_info()` 和 `download_cb_data()`
   - 需要指数权重？测试 `get_index_weight()` 和 `download_index_weight()`

3. **告诉我您的选择**：
   - 方式1：直接说函数名，如"请测试 get_holidays"
   - 方式2：说序号，如"请测试第22、24、43个函数"
   - 方式3：说分类，如"请测试1.5其他查询中的所有函数"

---

## 💡 测试建议

### 建议测试的函数组合

#### 组合1：节假日相关
```
22. get_holidays()
16. download_holiday_data()
```

#### 组合2：可转债相关
```
24. get_cb_info()
17. download_cb_data()
```

#### 组合3：指数权重相关
```
43. get_index_weight()
44. download_index_weight()
```

#### 组合4：数据下载全套
```
13. download_history_data()
16. download_holiday_data()
17. download_cb_data()
36. download_sector_data()
44. download_index_weight()
```

---

**文档版本**: 1.0  
**创建日期**: 2026-02-14  
**总函数数**: 49个  
**已测试**: 11个 (22.4%)  
**待测试**: 38个 (77.6%)
