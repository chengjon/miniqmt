# 故障排除指南

## Python 版本兼容性问题

### 问题描述

运行示例时出现以下错误：

```
ImportError: cannot import name 'datacenter' from 'xtquant'
```

### 原因分析

xtquant 库包含编译的二进制模块（.pyd 文件），目前只支持到 Python 3.13。如果使用 Python 3.14 或更高版本，会导致导入失败。

当前检测到的 Python 版本：**Python 3.14.2**

xtquant 提供的编译版本：
- datacenter.cp36-win_amd64.pyd (Python 3.6)
- datacenter.cp37-win_amd64.pyd (Python 3.7)
- datacenter.cp38-win_amd64.pyd (Python 3.8)
- datacenter.cp39-win_amd64.pyd (Python 3.9)
- datacenter.cp310-win_amd64.pyd (Python 3.10)
- datacenter.cp311-win_amd64.pyd (Python 3.11)
- datacenter.cp312-win_amd64.pyd (Python 3.12)
- datacenter.cp313-win_amd64.pyd (Python 3.13)
- ❌ **缺少 Python 3.14 版本**

### 解决方案

#### 方案 1: 使用 Python 3.13（推荐）

1. 下载并安装 Python 3.13：
   - 官方下载：https://www.python.org/downloads/
   - 选择 Python 3.13.x 版本

2. 创建虚拟环境：
   ```bash
   # 使用 Python 3.13 创建虚拟环境
   py -3.13 -m venv venv_py313
   
   # 激活虚拟环境
   venv_py313\Scripts\activate
   
   # 安装依赖
   pip install xtquant python-dotenv pandas numpy
   ```

3. 在虚拟环境中运行示例：
   ```bash
   python examples/example_00_config_usage.py
   ```

#### 方案 2: 使用 conda 环境

```bash
# 创建 Python 3.13 环境
conda create -n xtquant_env python=3.13

# 激活环境
conda activate xtquant_env

# 安装依赖
pip install xtquant python-dotenv pandas numpy
```

#### 方案 3: 使用系统已安装的 Python 3.13

如果系统中已经安装了 Python 3.13：

```bash
# Windows
py -3.13 examples/example_00_config_usage.py

# 或者指定完整路径
C:\Python313\python.exe examples/example_00_config_usage.py
```

### 验证安装

运行以下命令验证 xtquant 是否正确安装：

```bash
python -c "from xtquant import xtdata; print('✅ xtquant 安装成功')"
```

如果看到 "✅ xtquant 安装成功"，说明安装正确。

### 检查 Python 版本

```bash
python --version
```

确保显示的版本是 3.13.x 或更早。

## 其他常见问题

### 问题：找不到 MiniQMT 路径

**错误信息**：
```
MiniQMT路径不存在: D:\qmt\...
```

**解决方法**：
1. 检查 `.env` 文件中的 `MINI_QMT_PATH` 配置
2. 确保路径指向正确的 `userdata_mini` 或 `userdata` 目录
3. 路径示例：
   - 券商端：`D:\国金证券QMT交易端\userdata_mini`
   - 投研端：`D:\国金证券QMT交易端\userdata`

### 问题：连接失败

**错误信息**：
```
建立交易连接，返回0表示连接成功 1
```

**解决方法**：
1. 确保 MiniQMT 客户端正在运行
2. 检查 session_id 是否被占用
3. 尝试使用不同的 session_id
4. 检查防火墙设置

### 问题：缺少依赖包

**错误信息**：
```
ModuleNotFoundError: No module named 'xxx'
```

**解决方法**：
```bash
pip install python-dotenv pandas numpy xtquant
```

## 联系支持

如果问题仍未解决，请：

1. 查看 xtquant 官方文档：https://dict.thinktrader.net/nativeApi/
2. 检查 QMT 客户端版本是否最新
3. 联系 QMT 技术支持

---

**最后更新**: 2025-12-05
