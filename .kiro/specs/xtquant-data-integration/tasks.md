# 实施计划：XtQuant数据集成系统 - 返回格式支持

## 概述

本实施计划将为XtQuant数据集成系统添加多种返回格式支持。实现将分为以下几个阶段：创建格式转换器、更新数据获取模块、更新数据输出模块、添加测试，最后进行集成和验证。

## 任务

- [x] 1. 创建FormatConverter格式转换模块
  - 创建format_converter.py文件
  - 实现FormatConverter类的基础结构
  - 实现格式验证方法validate_format()
  - 定义支持的格式常量SUPPORTED_FORMATS
  - _需求: RF.1, RF.8_

- [ ] 2. 实现格式转换核心功能
  - [x] 2.1 实现to_dict()方法
    - 将DataFrame转换为字典列表格式
    - 使用df.to_dict('records')
    - 处理空DataFrame情况
    - _需求: RF.2_
  
  - [x] 2.2 实现to_list()方法
    - 将DataFrame转换为二维列表格式
    - 第一行为列名，后续为数据行
    - 使用df.columns.tolist()和df.values.tolist()
    - _需求: RF.3_
  
  - [x] 2.3 实现to_json()方法
    - 将DataFrame转换为JSON字符串
    - 使用df.to_json(orient='records', date_format='iso')
    - 确保日期格式正确
    - _需求: RF.4_
  
  - [x] 2.4 实现convert()主方法
    - 根据format_type调用相应的转换方法
    - 处理'dataframe'格式（直接返回）
    - 调用validate_format()验证格式
    - 实现错误处理
    - _需求: RF.1, RF.2, RF.3, RF.4, RF.8_

- [x] 3. 为FormatConverter编写属性测试
  - [x] 3.1 编写格式类型验证属性测试
    - **Property 1: 格式类型验证**
    - **验证需求: RF.8**
  
  - [x] 3.2 编写格式返回类型属性测试
    - **Property 2: DataFrame格式返回类型**
    - **Property 3: Dict格式返回类型和结构**
    - **Property 4: List格式返回类型和结构**
    - **Property 5: JSON格式返回类型和有效性**
    - **验证需求: RF.1, RF.2, RF.3, RF.4**
  
  - [x] 3.3 编写格式转换往返一致性属性测试
    - **Property 6: 格式转换往返一致性**
    - **验证需求: RF.5, RF.6, RF.7**

- [x] 4. 更新DataFetcher类添加return_format参数
  - [x] 4.1 在data_fetcher.py中导入FormatConverter
    - 添加from format_converter import FormatConverter
    - _需求: RF.1_
  
  - [x] 4.2 更新get_market_data()方法
    - 添加return_format='dataframe'参数
    - 在返回前调用FormatConverter.convert()
    - 更新文档字符串说明新参数
    - _需求: RF.1, RF.2, RF.3, RF.4, RF.9_
  
  - [x] 4.3 更新get_financial_data()方法
    - 添加return_format='dataframe'参数
    - 在返回前调用FormatConverter.convert()
    - 更新文档字符串
    - _需求: RF.1, RF.2, RF.3, RF.4, RF.9_
  
  - [x] 4.4 更新get_sector_stocks()方法
    - 添加return_format='dataframe'参数
    - 在返回前调用FormatConverter.convert()
    - 更新文档字符串
    - _需求: RF.1, RF.2, RF.3, RF.4, RF.9_
  
  - [x] 4.5 更新get_trading_dates()方法
    - 添加return_format='dataframe'参数
    - 在返回前调用FormatConverter.convert()
    - 更新文档字符串
    - _需求: RF.1, RF.2, RF.3, RF.4, RF.9_
  
  - [x] 4.6 更新get_instrument_detail()方法
    - 添加return_format='dataframe'参数
    - 在返回前调用FormatConverter.convert()
    - 更新文档字符串
    - _需求: RF.1, RF.2, RF.3, RF.4, RF.9_

- [ ] 5. 为DataFetcher编写属性测试
  - [ ] 5.1 编写默认格式行为属性测试
    - **Property 7: 默认格式行为**
    - **验证需求: RF.9**
  
  - [ ] 5.2 编写各方法的格式转换单元测试
    - 测试每个方法的所有格式选项
    - 验证返回类型正确
    - _需求: RF.1, RF.2, RF.3, RF.4_

- [~] 6. 检查点 - 确保所有测试通过
  - 确保所有测试通过，如有问题请询问用户

- [ ] 7. 更新DataOutput类支持多种输入格式
  - [~] 7.1 更新_to_dataframe()方法
    - 添加对dict列表的处理
    - 添加对二维list的处理（第一行为列名）
    - 添加对JSON字符串的处理（使用json.loads和pd.DataFrame）
    - 保持现有DataFrame和dict处理逻辑
    - _需求: RF.2, RF.3, RF.4_
  
  - [ ] 7.2 编写_to_dataframe()方法的单元测试
    - 测试各种输入格式的转换
    - 测试边缘情况（空数据、null值）
    - _需求: RF.2, RF.3, RF.4_

- [ ] 8. 更新example_usage.py添加新格式示例
  - [~] 8.1 添加dict格式使用示例
    - 创建example_dict_format()函数
    - 演示return_format='dict'的使用
    - 展示dict格式的数据结构
    - _需求: RF.2_
  
  - [~] 8.2 添加list格式使用示例
    - 创建example_list_format()函数
    - 演示return_format='list'的使用
    - 展示list格式的数据结构
    - _需求: RF.3_
  
  - [~] 8.3 添加json格式使用示例
    - 创建example_json_format()函数
    - 演示return_format='json'的使用
    - 展示JSON字符串的解析
    - _需求: RF.4_
  
  - [~] 8.4 添加格式对比示例
    - 创建example_format_comparison()函数
    - 同时获取相同数据的不同格式
    - 展示各格式的优缺点和使用场景
    - _需求: RF.1, RF.2, RF.3, RF.4_

- [ ] 9. 更新便捷函数支持return_format参数
  - [~] 9.1 更新fetch_market_data()便捷函数
    - 添加return_format参数并传递给DataFetcher
    - _需求: RF.9_
  
  - [~] 9.2 更新fetch_financial_data()便捷函数
    - 添加return_format参数并传递给DataFetcher
    - _需求: RF.9_
  
  - [~] 9.3 更新fetch_sector_stocks()便捷函数
    - 添加return_format参数并传递给DataFetcher
    - _需求: RF.9_

- [ ] 10. 添加错误处理和边缘情况处理
  - [~] 10.1 在FormatConverter中添加空DataFrame处理
    - 为每种格式返回适当的空结构
    - dict: 空列表[]
    - list: 只包含列名的列表
    - json: 空数组字符串"[]"
    - _需求: RF.2, RF.3, RF.4_
  
  - [~] 10.2 添加特殊字符和null值处理
    - 确保Unicode字符正确处理
    - 确保null/None值在各格式中正确表示
    - 添加数据类型转换的错误处理
    - _需求: RF.10, RF.11, RF.12_
  
  - [ ] 10.3 编写错误处理单元测试
    - 测试无效格式类型
    - 测试空数据转换
    - 测试特殊字符处理
    - 测试null值处理
    - _需求: RF.8, RF.10, RF.11, RF.12_

- [ ] 11. 集成测试和文档更新
  - [~] 11.1 编写端到端集成测试
    - 测试完整的数据获取和格式转换流程
    - 测试DataFetcher -> FormatConverter -> DataOutput链路
    - 验证所有格式在实际使用中正常工作
    - _需求: RF.1, RF.2, RF.3, RF.4_
  
  - [~] 11.2 更新README或使用说明文档
    - 添加return_format参数说明
    - 添加各格式的使用示例
    - 添加格式选择指南
    - 更新API文档
    - _需求: 4.5_
  
  - [~] 11.3 更新数据样例文档
    - 添加各种格式的输出示例
    - 展示格式转换前后的对比
    - _需求: 4.5_

- [~] 12. 最终检查点 - 确保所有测试通过
  - 运行所有单元测试和属性测试
  - 验证代码覆盖率达标
  - 确保所有测试通过，如有问题请询问用户

## 注意事项

- 标记为`*`的任务是可选的，可以跳过以加快MVP开发
- 每个任务都引用了具体的需求以便追溯
- 检查点确保增量验证
- 属性测试验证通用正确性属性
- 单元测试验证特定示例和边缘情况
