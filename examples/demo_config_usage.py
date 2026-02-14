# coding: utf-8
"""
配置使用演示
展示如何在不同场景下使用配置
"""

print("="*70)
print("配置使用演示")
print("="*70)
print()

# ==================== 场景1: 数据库连接 ====================
print("【场景1】数据库连接")
print("-" * 70)

from config import MYSQL_CONFIG

print("从 .env 文件读取MySQL配置:")
print(f"  主机: {MYSQL_CONFIG['host']}")
print(f"  端口: {MYSQL_CONFIG['port']}")
print(f"  数据库: {MYSQL_CONFIG['database']}")
print(f"  用户: {MYSQL_CONFIG['user']}")
print(f"  密码: {'*' * len(MYSQL_CONFIG['password'])} (已隐藏)")
print()

print("使用配置连接数据库:")
print("  conn = pymysql.connect(**MYSQL_CONFIG)")
print("  ✅ 配置可以直接展开使用")
print()

# ==================== 场景2: 交易系统初始化 ====================
print("【场景2】交易系统初始化")
print("-" * 70)

from config import MINI_QMT_PATH, ACCOUNT_ID, ACCOUNT_TYPE

print("从 .env 文件读取交易配置:")
print(f"  MiniQMT路径: {MINI_QMT_PATH}")
print(f"  账号ID: {ACCOUNT_ID}")
print(f"  账号类型: {ACCOUNT_TYPE}")
print()

print("使用配置初始化交易系统:")
print("  trader = XtQuantTrader(MINI_QMT_PATH, session_id)")
print("  account = StockAccount(ACCOUNT_ID, ACCOUNT_TYPE)")
print("  ✅ 无需硬编码路径和账号信息")
print()

# ==================== 场景3: 数据采集 ====================
print("【场景3】数据采集")
print("-" * 70)

from config import TEST_STOCKS, KLINE_PERIODS, DATA_START_TIME

print("从 .env 文件读取数据采集配置:")
print(f"  测试股票: {TEST_STOCKS}")
print(f"  K线周期: {KLINE_PERIODS}")
print(f"  起始时间: {DATA_START_TIME}")
print()

print("使用配置进行数据采集:")
print("  for stock in TEST_STOCKS:")
print("      for period in KLINE_PERIODS:")
print("          download_history_data(stock, period, DATA_START_TIME)")
print("  ✅ 配置灵活，易于修改")
print()

# ==================== 场景4: 条件判断 ====================
print("【场景4】条件判断")
print("-" * 70)

from config import SAVE_FINANCIAL, SAVE_REALTIME

print("从 .env 文件读取布尔配置:")
print(f"  保存财务数据: {SAVE_FINANCIAL}")
print(f"  保存实时数据: {SAVE_REALTIME}")
print()

print("使用配置进行条件判断:")
if SAVE_FINANCIAL:
    print("  ✅ 将保存财务数据")
else:
    print("  ⊘ 跳过财务数据")

if SAVE_REALTIME:
    print("  ✅ 将保存实时数据")
else:
    print("  ⊘ 跳过实时数据")
print()

# ==================== 场景5: 配置验证 ====================
print("【场景5】配置验证")
print("-" * 70)

from config import config

print("检查配置完整性:")
required_keys = [
    'MYSQL_HOST', 'MYSQL_USER', 'MYSQL_PASSWORD',
    'MINI_QMT_PATH', 'ACCOUNT_ID', 'TEST_STOCKS'
]

all_present = True
for key in required_keys:
    value = config.get(key)
    if value:
        print(f"  ✅ {key}: 已配置")
    else:
        print(f"  ❌ {key}: 未配置")
        all_present = False

print()
if all_present:
    print("✅ 所有必需配置项都已设置")
else:
    print("❌ 部分配置项缺失，请检查 .env 文件")
print()

# ==================== 场景6: 动态配置 ====================
print("【场景6】动态配置")
print("-" * 70)

print("支持的配置类型:")
print("  • 字符串: config.get('KEY', 'default')")
print("  • 整数:   config.get_int('KEY', 0)")
print("  • 布尔:   config.get_bool('KEY', False)")
print("  • 列表:   config.get_list('KEY', [])")
print()

print("示例:")
print(f"  端口号(整数): {config.get_int('MYSQL_PORT', 3306)}")
print(f"  保存财务(布尔): {config.get_bool('SAVE_FINANCIAL', True)}")
print(f"  股票列表(列表): {config.get_list('TEST_STOCKS', [])}")
print()

# ==================== 总结 ====================
print("="*70)
print("配置使用总结")
print("="*70)
print()
print("✅ 优点:")
print("  1. 敏感信息不在代码中，更安全")
print("  2. 配置集中管理，易于维护")
print("  3. 支持多环境部署（开发/测试/生产）")
print("  4. 类型安全，自动转换")
print("  5. 支持默认值，容错性好")
print()
print("📝 使用建议:")
print("  1. 修改配置后重启程序")
print("  2. 不要提交 .env 文件到版本控制")
print("  3. 定期更换敏感信息（如密码）")
print("  4. 使用 verify_config.py 验证配置")
print()
print("="*70)
