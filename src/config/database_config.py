# coding: utf-8
"""
数据库配置文件
注意：此文件已弃用，请使用 config.py 和 .env 文件进行配置
"""

import warnings
from config import (
    MYSQL_CONFIG,
    TEST_STOCKS,
    KLINE_PERIODS,
    DATA_START_TIME,
    SAVE_FINANCIAL,
    SAVE_REALTIME
)

warnings.warn(
    "database_config.py 已弃用，请直接从 config.py 导入配置",
    DeprecationWarning,
    stacklevel=2
)

# 为了向后兼容，保留这些变量
SAVE_CONFIG = {
    'stock_list': TEST_STOCKS,
    'periods': KLINE_PERIODS,
    'save_financial': SAVE_FINANCIAL,
    'save_realtime': SAVE_REALTIME,
    'kline_start_time': DATA_START_TIME,
    'kline_count': 100,
}

SECTOR_CONFIG = {
    'sector_list': [
        '沪深A股',
        '上证50',
        '沪深300',
        '中证500',
        '创业板',
        '科创板',
    ],
}

CALENDAR_CONFIG = {
    'exchanges': ['SH', 'SZ'],
    'start_time': '20200101',
    'end_time': '20251231',
}
