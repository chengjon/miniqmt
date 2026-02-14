"""
Configuration Loader Module

This module provides configuration loading and validation functionality
for XtQuant examples. It supports loading from environment variables
and configuration files.
"""

import os
from dataclasses import dataclass, field
from typing import List, Optional, Dict, Any
from pathlib import Path
from dotenv import load_dotenv


@dataclass
class QMTConfig:
    """QMT client configuration"""
    path: str
    account_id: str
    account_type: str = 'STOCK'
    
    def validate(self) -> bool:
        """Validate QMT configuration"""
        if not self.path:
            raise ValueError("QMT path is required")
        if not self.account_id:
            raise ValueError("Account ID is required")
        if self.account_type not in ['STOCK', 'CREDIT', 'FUTURE']:
            raise ValueError(f"Invalid account type: {self.account_type}")
        return True


@dataclass
class VIPConfig:
    """VIP server configuration"""
    token: str = ''
    servers: List[str] = field(default_factory=lambda: [
        '115.231.218.73:55310',
        '115.231.218.79:55310',
        '42.228.16.211:55300',
        '42.228.16.210:55300',
        '36.99.48.20:55300',
        '36.99.48.21:55300'
    ])
    enable_kline_mirror: bool = True
    
    def validate(self) -> bool:
        """Validate VIP configuration"""
        if self.token and not isinstance(self.token, str):
            raise ValueError("VIP token must be a string")
        if not self.servers:
            raise ValueError("At least one VIP server is required")
        return True


@dataclass
class ServerConfig:
    """Specific server configuration"""
    ip: str = ''
    port: int = 55300
    username: str = ''
    password: str = ''
    
    def validate(self) -> bool:
        """Validate server configuration"""
        if self.ip and not isinstance(self.ip, str):
            raise ValueError("Server IP must be a string")
        if self.port and not (1 <= self.port <= 65535):
            raise ValueError(f"Invalid port number: {self.port}")
        return True


@dataclass
class MarketConfig:
    """Market configuration"""
    init_markets: List[str] = field(default_factory=lambda: ['SH', 'SZ', 'BJ'])
    data_dir: str = 'data'
    
    def validate(self) -> bool:
        """Validate market configuration"""
        valid_markets = ['SH', 'SZ', 'BJ', 'DF', 'GF', 'IF', 'SF', 'ZF', 'INE', 'SHO', 'SZO']
        for market in self.init_markets:
            if market not in valid_markets:
                raise ValueError(f"Invalid market: {market}")
        return True


@dataclass
class SessionConfig:
    """Session configuration"""
    session_id_range: tuple = (100, 200)
    
    def validate(self) -> bool:
        """Validate session configuration"""
        if len(self.session_id_range) != 2:
            raise ValueError("Session ID range must have exactly 2 values")
        start, end = self.session_id_range
        if start >= end:
            raise ValueError("Session ID range start must be less than end")
        if start < 0:
            raise ValueError("Session ID range start must be non-negative")
        return True


@dataclass
class LogConfig:
    """Logging configuration"""
    log_level: str = 'INFO'
    log_file: str = ''
    
    def validate(self) -> bool:
        """Validate logging configuration"""
        valid_levels = ['DEBUG', 'INFO', 'WARNING', 'ERROR', 'CRITICAL']
        if self.log_level not in valid_levels:
            raise ValueError(f"Invalid log level: {self.log_level}")
        return True


@dataclass
class Config:
    """Main configuration class"""
    qmt: QMTConfig
    vip: VIPConfig = field(default_factory=VIPConfig)
    server: ServerConfig = field(default_factory=ServerConfig)
    market: MarketConfig = field(default_factory=MarketConfig)
    session: SessionConfig = field(default_factory=SessionConfig)
    log: LogConfig = field(default_factory=LogConfig)
    
    @classmethod
    def load_from_env(cls, env_file: str = '.env') -> 'Config':
        """
        Load configuration from environment variables
        
        Args:
            env_file: Path to .env file
            
        Returns:
            Config: Configuration object
        """
        # Load .env file if it exists
        if os.path.exists(env_file):
            load_dotenv(env_file)
        
        # QMT configuration
        qmt = QMTConfig(
            path=os.getenv('QMT_PATH', ''),
            account_id=os.getenv('ACCOUNT_ID', ''),
            account_type=os.getenv('ACCOUNT_TYPE', 'STOCK')
        )
        
        # VIP configuration
        vip_servers_str = os.getenv('VIP_SERVERS', '')
        vip_servers = [s.strip() for s in vip_servers_str.split(',')] if vip_servers_str else VIPConfig().servers
        vip = VIPConfig(
            token=os.getenv('VIP_TOKEN', ''),
            servers=vip_servers,
            enable_kline_mirror=os.getenv('ENABLE_KLINE_MIRROR', 'true').lower() == 'true'
        )
        
        # Server configuration
        server = ServerConfig(
            ip=os.getenv('SERVER_IP', ''),
            port=int(os.getenv('SERVER_PORT', '55300')),
            username=os.getenv('SERVER_USERNAME', ''),
            password=os.getenv('SERVER_PASSWORD', '')
        )
        
        # Market configuration
        init_markets_str = os.getenv('INIT_MARKETS', 'SH,SZ,BJ')
        init_markets = [m.strip() for m in init_markets_str.split(',')]
        market = MarketConfig(
            init_markets=init_markets,
            data_dir=os.getenv('DATA_DIR', 'data')
        )
        
        # Session configuration
        session_range_str = os.getenv('SESSION_ID_RANGE', '100-200')
        session_range = tuple(map(int, session_range_str.split('-')))
        session = SessionConfig(session_id_range=session_range)
        
        # Log configuration
        log = LogConfig(
            log_level=os.getenv('LOG_LEVEL', 'INFO'),
            log_file=os.getenv('LOG_FILE', '')
        )
        
        return cls(
            qmt=qmt,
            vip=vip,
            server=server,
            market=market,
            session=session,
            log=log
        )
    
    @classmethod
    def load_from_file(cls, file_path: str) -> 'Config':
        """
        Load configuration from a file
        
        Args:
            file_path: Path to configuration file
            
        Returns:
            Config: Configuration object
        """
        return cls.load_from_env(file_path)
    
    def validate(self) -> bool:
        """
        Validate all configuration sections
        
        Returns:
            bool: True if all configurations are valid
            
        Raises:
            ValueError: If any configuration is invalid
        """
        self.qmt.validate()
        self.vip.validate()
        self.server.validate()
        self.market.validate()
        self.session.validate()
        self.log.validate()
        return True
    
    def to_dict(self) -> Dict[str, Any]:
        """
        Convert configuration to dictionary
        
        Returns:
            Dict: Configuration as dictionary
        """
        return {
            'qmt': {
                'path': self.qmt.path,
                'account_id': self.qmt.account_id,
                'account_type': self.qmt.account_type
            },
            'vip': {
                'token': self.vip.token,
                'servers': self.vip.servers,
                'enable_kline_mirror': self.vip.enable_kline_mirror
            },
            'server': {
                'ip': self.server.ip,
                'port': self.server.port,
                'username': self.server.username,
                'password': self.server.password
            },
            'market': {
                'init_markets': self.market.init_markets,
                'data_dir': self.market.data_dir
            },
            'session': {
                'session_id_range': self.session.session_id_range
            },
            'log': {
                'log_level': self.log.log_level,
                'log_file': self.log.log_file
            }
        }
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Config':
        """
        Create configuration from dictionary
        
        Args:
            data: Configuration dictionary
            
        Returns:
            Config: Configuration object
        """
        qmt = QMTConfig(**data['qmt'])
        vip = VIPConfig(**data['vip'])
        server = ServerConfig(**data['server'])
        market = MarketConfig(**data['market'])
        session = SessionConfig(**data['session'])
        log = LogConfig(**data['log'])
        
        return cls(
            qmt=qmt,
            vip=vip,
            server=server,
            market=market,
            session=session,
            log=log
        )


# Global configuration instance
_config: Optional[Config] = None


def get_config(reload: bool = False) -> Config:
    """
    Get global configuration instance
    
    Args:
        reload: Whether to reload configuration from environment
        
    Returns:
        Config: Global configuration instance
    """
    global _config
    if _config is None or reload:
        _config = Config.load_from_env()
        _config.validate()
    return _config


def set_config(config: Config) -> None:
    """
    Set global configuration instance
    
    Args:
        config: Configuration object to set
    """
    global _config
    config.validate()
    _config = config
