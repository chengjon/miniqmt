# coding: utf-8
"""
测试配置导入
验证各个模块能否正确导入配置
"""

print("="*60)
print("测试配置导入")
print("="*60)
print()

# 测试1: 直接从 config.py 导入
print("【测试1】从 config.py 导入配置")
try:
    from config import (
        MINI_QMT_PATH,
        ACCOUNT_ID,
        ACCOUNT_TYPE,
        MYSQL_CONFIG,
        TEST_STOCKS,
        KLINE_PERIODS
    )
    print("✅ config.py 导入成功")
    print(f"   - MiniQMT路径: {MINI_QMT_PATH[:50]}...")
    print(f"   - 账号ID: {ACCOUNT_ID}")
    print(f"   - MySQL主机: {MYSQL_CONFIG['host']}")
    print(f"   - 测试股票数量: {len(TEST_STOCKS)}")
except Exception as e:
    print(f"❌ config.py 导入失败: {e}")

print()

# 测试2: 从 database_config.py 导入（向后兼容）
print("【测试2】从 database_config.py 导入配置（向后兼容）")
try:
    import warnings
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", DeprecationWarning)
        from database_config import MYSQL_CONFIG as DB_CONFIG
    print("✅ database_config.py 导入成功（已弃用但仍可用）")
    print(f"   - MySQL主机: {DB_CONFIG['host']}")
except Exception as e:
    print(f"❌ database_config.py 导入失败: {e}")

print()

# 测试3: 验证 .env 文件是否存在
print("【测试3】检查 .env 文件")
import os
if os.path.exists('.env'):
    print("✅ .env 文件存在")
    with open('.env', 'r', encoding='utf-8') as f:
        lines = [line.strip() for line in f if line.strip() and not line.startswith('#')]
        print(f"   - 配置项数量: {len(lines)}")
else:
    print("❌ .env 文件不存在")
    print("   请复制 .env.example 为 .env 并修改配置")

print()

# 测试4: 验证配置值类型
print("【测试4】验证配置值类型")
try:
    from config import MYSQL_CONFIG, TEST_STOCKS, KLINE_PERIODS, SAVE_FINANCIAL
    
    checks = [
        (isinstance(MYSQL_CONFIG, dict), "MYSQL_CONFIG 是字典类型"),
        (isinstance(TEST_STOCKS, list), "TEST_STOCKS 是列表类型"),
        (isinstance(KLINE_PERIODS, list), "KLINE_PERIODS 是列表类型"),
        (isinstance(SAVE_FINANCIAL, bool), "SAVE_FINANCIAL 是布尔类型"),
        (isinstance(MYSQL_CONFIG.get('port'), int), "MySQL端口是整数类型"),
    ]
    
    all_passed = True
    for passed, desc in checks:
        if passed:
            print(f"✅ {desc}")
        else:
            print(f"❌ {desc}")
            all_passed = False
    
    if all_passed:
        print("\n✅ 所有类型检查通过")
    else:
        print("\n❌ 部分类型检查失败")
        
except Exception as e:
    print(f"❌ 类型验证失败: {e}")

print()

# 测试5: 测试配置在实际模块中的使用
print("【测试5】测试配置在实际模块中的使用")
try:
    # 模拟 save_to_database.py 的导入
    from config import MYSQL_CONFIG as DB_CFG
    print("✅ save_to_database.py 可以导入配置")
    print(f"   - 数据库: {DB_CFG['database']}")
    
    # 模拟 test_all_functions.py 的导入
    from config import MINI_QMT_PATH, ACCOUNT_ID, TEST_STOCKS
    print("✅ test_all_functions.py 可以导入配置")
    print(f"   - 账号: {ACCOUNT_ID}")
    print(f"   - 测试股票: {', '.join(TEST_STOCKS)}")
    
except Exception as e:
    print(f"❌ 模块导入测试失败: {e}")

print()
print("="*60)
print("配置导入测试完成")
print("="*60)
