# coding: utf-8
"""
配置验证脚本
验证配置是否正确加载
"""

from config import (
    MINI_QMT_PATH,
    ACCOUNT_ID,
    ACCOUNT_TYPE,
    MYSQL_CONFIG,
    TEST_STOCKS,
    KLINE_PERIODS,
    DATA_START_TIME,
    SAVE_FINANCIAL,
    SAVE_REALTIME,
    print_config
)

def verify_config():
    """验证配置"""
    print("正在验证配置...")
    print()
    
    errors = []
    warnings = []
    
    # 验证MiniQMT配置
    if not MINI_QMT_PATH:
        errors.append("MINI_QMT_PATH 未配置")
    
    if not ACCOUNT_ID:
        warnings.append("ACCOUNT_ID 未配置（如果不使用交易功能可忽略）")
    
    # 验证MySQL配置
    if not MYSQL_CONFIG['host']:
        errors.append("MYSQL_HOST 未配置")
    
    if not MYSQL_CONFIG['user']:
        errors.append("MYSQL_USER 未配置")
    
    if not MYSQL_CONFIG['password']:
        errors.append("MYSQL_PASSWORD 未配置")
    
    if not MYSQL_CONFIG['database']:
        errors.append("MYSQL_DATABASE 未配置")
    
    # 验证数据采集配置
    if not TEST_STOCKS:
        warnings.append("TEST_STOCKS 未配置，将使用默认值")
    
    if not KLINE_PERIODS:
        warnings.append("KLINE_PERIODS 未配置，将使用默认值")
    
    # 输出验证结果
    print_config()
    print()
    
    if errors:
        print("❌ 发现配置错误:")
        for error in errors:
            print(f"  - {error}")
        print()
        return False
    
    if warnings:
        print("⚠️  配置警告:")
        for warning in warnings:
            print(f"  - {warning}")
        print()
    
    print("✅ 配置验证通过！")
    return True


if __name__ == "__main__":
    success = verify_config()
    exit(0 if success else 1)
