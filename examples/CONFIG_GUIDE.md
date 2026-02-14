# 配置文件使用指南

## 为什么使用配置文件？

✅ **安全性** - 敏感信息不会出现在代码中
✅ **便捷性** - 修改配置无需改动代码
✅ **可维护性** - 统一管理所有配置项
✅ **版本控制** - .env 文件不会被提交到 Git

## 配置文件位置

```
项目根目录/
├── .env              # 实际配置文件（不提交到Git）
├── .env.example      # 配置模板（可提交到Git）
└── examples/
    └── example_00_config_usage.py  # 配置使用示例
```

## 配置项说明

### 必需配置

```env
# MiniQMT客户端路径
# 券商端: D:\qmt\迅投极速交易终端\userdata_mini
# 投研端: D:\qmt\迅投极速交易终端\userdata
MINI_QMT_PATH=D:\qmt\投研\迅投极速交易终端睿智融科版\userdata

# 交易账号
ACCOUNT_ID=你的账号

# 账号类型: STOCK(股票) / CREDIT(信用) / FUTURE(期货)
ACCOUNT_TYPE=STOCK
```

### 可选配置

```env
# VIP Token（使用VIP服务时需要）
VIP_TOKEN=你的token

# 测试股票列表
TEST_STOCKS=600000.SH,000001.SZ,000300.SH

# K线周期
KLINE_PERIODS=1d,1m,5m

# 数据起始时间
DATA_START_TIME=20240101
```

## 使用方法

### 1. 安装依赖

```bash
pip install python-dotenv
```

### 2. 创建配置文件

复制 `.env.example` 为 `.env`：

```bash
# Windows
copy .env.example .env

# Linux/Mac
cp .env.example .env
```

### 3. 修改配置

编辑 `.env` 文件，填入你的实际配置：

```env
MINI_QMT_PATH=D:\qmt\投研\迅投极速交易终端睿智融科版\userdata
ACCOUNT_ID=8886873933
ACCOUNT_TYPE=STOCK
```

### 4. 验证配置

运行配置验证脚本：

```bash
python examples/example_00_config_usage.py
```

输出示例：
```
============================================================
配置信息
============================================================
MiniQMT路径: D:\qmt\投研\迅投极速交易终端睿智融科版\userdata
账号ID: 8886****3933
账号类型: STOCK
测试股票: ['600000.SH', '000001.SZ', '000300.SH']
K线周期: ['1d', '1m', '5m']
数据起始时间: 20240101
============================================================

✅ 配置验证通过
```

### 5. 在代码中使用

```python
import os
from pathlib import Path
from dotenv import load_dotenv

# 加载配置文件
env_path = Path(__file__).parent.parent / '.env'
load_dotenv(dotenv_path=env_path)

# 读取配置
MINI_QMT_PATH = os.getenv('MINI_QMT_PATH')
ACCOUNT_ID = os.getenv('ACCOUNT_ID')
ACCOUNT_TYPE = os.getenv('ACCOUNT_TYPE', 'STOCK')

# 使用配置
from xtquant.xttype import StockAccount
acc = StockAccount(ACCOUNT_ID, ACCOUNT_TYPE)
```

## 支持配置文件的示例

以下示例已支持从配置文件读取参数：

- ✅ `example_00_config_usage.py` - 配置文件使用示例
- ✅ `example_10_simple_trading_with_config.py` - 简单交易（配置文件版）

## 常见问题

### Q1: 找不到 .env 文件？

**解决方法**：
1. 确保 .env 文件在项目根目录
2. 检查文件名是否正确（不是 .env.txt）
3. 使用绝对路径加载：
   ```python
   load_dotenv(dotenv_path='D:/your/project/.env')
   ```

### Q2: 配置没有生效？

**解决方法**：
1. 确认已安装 python-dotenv：`pip install python-dotenv`
2. 确认已调用 `load_dotenv()`
3. 检查配置项名称是否正确（区分大小写）
4. 使用 `print(os.getenv('KEY'))` 调试

### Q3: 如何保护敏感信息？

**最佳实践**：
1. 将 `.env` 添加到 `.gitignore`
2. 提供 `.env.example` 作为模板
3. 在文档中说明如何配置
4. 不要在代码中硬编码敏感信息

### Q4: 多环境配置怎么办？

**解决方法**：
```bash
# 开发环境
.env.development

# 测试环境
.env.test

# 生产环境
.env.production
```

在代码中根据环境变量选择：
```python
env = os.getenv('ENV', 'development')
load_dotenv(dotenv_path=f'.env.{env}')
```

## 安全建议

⚠️ **重要提示**：

1. **永远不要提交 .env 文件到 Git**
   ```bash
   # .gitignore
   .env
   .env.local
   ```

2. **使用环境变量模板**
   ```bash
   # .env.example（可以提交）
   MINI_QMT_PATH=请填写你的路径
   ACCOUNT_ID=请填写你的账号
   ACCOUNT_TYPE=STOCK
   ```

3. **定期更换敏感信息**
   - 定期更换 VIP Token
   - 不同环境使用不同账号

4. **限制文件权限**
   ```bash
   # Linux/Mac
   chmod 600 .env
   ```

## 参考资料

- [python-dotenv 文档](https://github.com/theskumar/python-dotenv)
- [环境变量最佳实践](https://12factor.net/config)

---

**最后更新**: 2025-12-05
