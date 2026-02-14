# XtQuant数据集成系统 - 项目结构说明

## 目录结构

```
miniQMT/
├── src/                          # 源代码目录
│   ├── core/                     # 核心业务模块
│   │   ├── __init__.py
│   │   ├── data_fetcher.py       # 数据获取模块
│   │   ├── data_output.py        # 数据输出模块
│   │   ├── format_converter.py   # 格式转换模块
│   │   └── save_to_database.py   # 数据库保存模块
│   ├── config/                   # 配置模块
│   │   ├── __init__.py
│   │   ├── config.py             # 通用配置
│   │   └── database_config.py    # 数据库配置
│   └── utils/                    # 工具模块
│       └── __init__.py
│
├── tests/                        # 测试目录
│   ├── __init__.py
│   ├── unit/                     # 单元测试
│   │   ├── test_all_functions.py
│   │   ├── test_config_import.py
│   │   ├── test_format_converter.py
│   │   ├── test_improved_output.py
│   │   ├── test_output.py
│   │   ├── test_task_4_4.py
│   │   ├── test_to_json.py
│   │   └── test.py
│   └── property/                 # 属性测试（基于Hypothesis）
│       └── test_format_converter_properties.py
│
├── examples/                     # 示例代码
│   ├── demo_config_usage.py      # 配置使用示例
│   ├── example_usage.py          # 基本使用示例
│   └── verify_config.py          # 配置验证示例
│
├── docs/                         # 文档目录
│   ├── api/                      # API文档和使用说明
│   │   ├── code_examples.html.md
│   │   ├── README.md
│   │   ├── xtdata.html.md
│   │   ├── xttrader.html.md
│   │   ├── 配置说明.md
│   │   ├── 数据获取使用说明.md
│   │   └── 数据样例文档.md
│   └── reports/                  # 报告文档
│       ├── 函数返回值检查报告.md
│       ├── 数据库保存说明.md
│       ├── 测试说明.md
│       ├── 输出改进总结.md
│       └── 配置迁移完成报告.md
│
├── .kiro/                        # Kiro配置和规范
│   └── specs/                    # 功能规范
│       └── xtquant-data-integration/
│
├── .env.example                  # 环境变量示例
├── .env                          # 环境变量（不提交到版本控制）
├── .gitignore                    # Git忽略文件
└── PROJECT_STRUCTURE.md          # 本文件

```

## 模块说明

### src/core/ - 核心模块
包含系统的核心业务逻辑：
- **data_fetcher.py**: 封装XtQuant API的数据获取功能
- **data_output.py**: 处理数据的多种输出方式（打印、CSV、MySQL）
- **format_converter.py**: 实现DataFrame到多种格式的转换（dict、list、json）
- **save_to_database.py**: 数据库操作相关功能

### src/config/ - 配置模块
管理系统配置：
- **config.py**: 通用配置管理
- **database_config.py**: 数据库连接配置

### tests/ - 测试模块
- **unit/**: 单元测试，测试特定功能和边缘情况
- **property/**: 属性测试，使用Hypothesis进行基于属性的测试

### examples/ - 示例代码
提供各种使用场景的示例代码，帮助用户快速上手

### docs/ - 文档
- **api/**: API文档和使用说明
- **reports/**: 开发过程中的报告和总结

## 使用方法

### 导入模块

```python
# 从核心模块导入
from src.core import DataFetcher, DataOutput, FormatConverter

# 从配置模块导入
from src.config import Config, DatabaseConfig

# 使用示例
fetcher = DataFetcher()
data = fetcher.get_market_data(
    stock_list=['600000.SH'],
    period='1d',
    count=10,
    return_format='dict'  # 支持 'dataframe', 'dict', 'list', 'json'
)
```

### 运行测试

```bash
# 运行所有测试
python -m pytest tests/

# 运行单元测试
python -m pytest tests/unit/

# 运行属性测试
python -m pytest tests/property/

# 运行特定测试文件
python -m pytest tests/unit/test_format_converter.py -v
```

### 查看示例

```bash
# 运行配置示例
python examples/demo_config_usage.py

# 运行基本使用示例
python examples/example_usage.py
```

## 开发指南

### 添加新功能
1. 在 `src/core/` 或 `src/utils/` 中添加新模块
2. 在对应的 `__init__.py` 中导出公共接口
3. 在 `tests/unit/` 中添加单元测试
4. 在 `examples/` 中添加使用示例
5. 更新 `docs/api/` 中的文档

### 代码规范
- 使用 UTF-8 编码，文件头添加 `# coding: utf-8`
- 遵循 PEP 8 代码风格
- 为所有公共函数和类添加文档字符串
- 编写测试覆盖新功能

## 迁移说明

本项目已从扁平结构重组为模块化结构，主要变更：
- 源代码文件移至 `src/` 目录
- 测试文件移至 `tests/` 目录
- 文档文件移至 `docs/` 目录
- 示例文件移至 `examples/` 目录

如果你的代码中有导入语句，可能需要更新导入路径。
