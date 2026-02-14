# coding: utf-8
"""
配置管理模块
从.env文件加载配置信息
"""

import os
from pathlib import Path


class Config:
    """配置管理类"""
    
    def __init__(self, env_file='.env'):
        """
        初始化配置
        
        Args:
            env_file: .env文件路径，默认为当前目录下的.env
        """
        self.env_file = env_file
        self._config = {}
        self._load_env()
    
    def _load_env(self):
        """从.env文件加载配置"""
        env_path = Path(self.env_file)
        
        if not env_path.exists():
            print(f"警告: 配置文件 {self.env_file} 不存在")
            return
        
        with open(env_path, 'r', encoding='utf-8') as f:
            for line in f:
                line = line.strip()
                
                # 跳过空行和注释
                if not line or line.startswith('#'):
                    continue
                
                # 解析键值对
                if '=' in line:
                    key, value = line.split('=', 1)
                    key = key.strip()
                    value = value.strip()
                    
                    # 移除值两端的引号
                    if value.startswith('"') and value.endswith('"'):
                        value = value[1:-1]
                    elif value.startswith("'") and value.endswith("'"):
                        value = value[1:-1]
                    
                    self._config[key] = value
    
    def get(self, key, default=None):
        """
        获取配置值
        
        Args:
            key: 配置键
            default: 默认值
            
        Returns:
            配置值或默认值
        """
        return self._config.get(key, default)
    
    def get_int(self, key, default=0):
        """获取整数配置值"""
        value = self.get(key, default)
        try:
            return int(value)
        except (ValueError, TypeError):
            return default
    
    def get_bool(self, key, default=False):
        """获取布尔配置值"""
        value = self.get(key, default)
        if isinstance(value, bool):
            return value
        if isinstance(value, str):
            return value.lower() in ('true', 'yes', '1', 'on')
        return default
    
    def get_list(self, key, default=None, separator=','):
        """获取列表配置值"""
        if default is None:
            default = []
        value = self.get(key)
        if not value:
            return default
        return [item.strip() for item in value.split(separator) if item.strip()]


# 创建全局配置实例
config = Config()


# ==================== MiniQMT配置 ====================
MINI_QMT_PATH = config.get('MINI_QMT_PATH', r'D:\qmt\投研\迅投极速交易终端睿智融科版\userdata')
ACCOUNT_ID = config.get('ACCOUNT_ID', '2000128')
ACCOUNT_TYPE = config.get('ACCOUNT_TYPE', 'STOCK')

# ==================== MySQL配置 ====================
MYSQL_CONFIG = {
    'host': config.get('MYSQL_HOST', '192.168.123.104'),
    'user': config.get('MYSQL_USER', 'root'),
    'password': config.get('MYSQL_PASSWORD', ''),
    'port': config.get_int('MYSQL_PORT', 3306),
    'database': config.get('MYSQL_DATABASE', 'miniqmt'),
    'charset': config.get('MYSQL_CHARSET', 'utf8mb4')
}

# ==================== 数据采集配置 ====================
TEST_STOCKS = config.get_list('TEST_STOCKS', ['600000.SH', '000001.SZ', '000300.SH'])
KLINE_PERIODS = config.get_list('KLINE_PERIODS', ['1d', '1m', '5m'])
DATA_START_TIME = config.get('DATA_START_TIME', '20240101')
SAVE_FINANCIAL = config.get_bool('SAVE_FINANCIAL', True)
SAVE_REALTIME = config.get_bool('SAVE_REALTIME', True)


def print_config():
    """打印当前配置（隐藏敏感信息）"""
    print("="*60)
    print("当前配置信息")
    print("="*60)
    print(f"MiniQMT路径: {MINI_QMT_PATH}")
    print(f"账号ID: {ACCOUNT_ID}")
    print(f"账号类型: {ACCOUNT_TYPE}")
    print(f"\nMySQL主机: {MYSQL_CONFIG['host']}")
    print(f"MySQL端口: {MYSQL_CONFIG['port']}")
    print(f"MySQL数据库: {MYSQL_CONFIG['database']}")
    print(f"MySQL用户: {MYSQL_CONFIG['user']}")
    print(f"MySQL密码: {'*' * len(MYSQL_CONFIG['password'])}")
    print(f"\n测试股票: {TEST_STOCKS}")
    print(f"K线周期: {KLINE_PERIODS}")
    print(f"数据起始时间: {DATA_START_TIME}")
    print(f"保存财务数据: {SAVE_FINANCIAL}")
    print(f"保存实时数据: {SAVE_REALTIME}")
    print("="*60)


if __name__ == "__main__":
    print_config()
