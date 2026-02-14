"""
VIP Connection Module

This module provides functions for connecting to XtQuant VIP servers
with token authentication and K-line mirror support.
"""

from typing import List, Optional
from xtquant import xtdatacenter as xtdc
from xtquant import xtdata


def connect_vip_server(
    token: str,
    server_list: List[str],
    enable_kline_mirror: bool = True,
    markets: Optional[List[str]] = None,
    data_dir: str = 'data',
    port_range: tuple = (58620, 58650)
) -> Optional[int]:
    """
    Connect to VIP server with token authentication
    
    Args:
        token: VIP token from https://xuntou.net/#/userInfo
        server_list: List of VIP server addresses (e.g., ['115.231.218.73:55310'])
        enable_kline_mirror: Whether to enable K-line full push
        markets: List of markets to enable K-line mirror for (e.g., ['SH', 'SZ', 'BJ'])
        data_dir: Directory for storing market data
        port_range: Port range for listening (start, end)
        
    Returns:
        int: Listening port number, or None if connection failed
        
    Example:
        >>> token = 'your_vip_token'
        >>> servers = ['115.231.218.73:55310', '115.231.218.79:55310']
        >>> port = connect_vip_server(token, servers)
        >>> if port:
        ...     print(f'Connected on port {port}')
    """
    try:
        # Set data directory
        xtdc.set_data_home_dir(data_dir)
        
        # Set VIP token
        xtdc.set_token(token)
        
        # Set connection pool (优选服务器列表)
        xtdc.set_allow_optmize_address(server_list)
        
        # Enable K-line mirror if requested
        if enable_kline_mirror:
            xtdc.set_kline_mirror_enabled(True)
            
            # Set specific markets for K-line mirror if provided
            if markets:
                xtdc.set_kline_mirror_markets(markets)
        
        # Initialize xtdatacenter
        xtdc.init()
        
        # Listen on port
        listen_port = xtdc.listen(port=port_range)
        
        # Connect xtdata
        xtdata.connect(port=listen_port)
        
        print(f'VIP server connected successfully on port {listen_port}')
        print(f'Data directory: {xtdata.data_dir}')
        
        # Get and display server status
        servers = xtdata.get_quote_server_status()
        print('Connected servers:')
        for k, v in servers.items():
            print(f'  {k}: {v}')
        
        return listen_port
        
    except Exception as e:
        print(f'Error connecting to VIP server: {e}')
        return None


def connect_vip_with_config(
    token: str,
    server_list: List[str],
    init_markets: List[str],
    enable_kline_mirror: bool = True,
    data_dir: str = 'data'
) -> Optional[int]:
    """
    Connect to VIP server with detailed market configuration
    
    Args:
        token: VIP token
        server_list: List of VIP server addresses
        init_markets: Markets to initialize (e.g., ['SH', 'SZ', 'BJ'])
        enable_kline_mirror: Whether to enable K-line mirror
        data_dir: Data directory
        
    Returns:
        int: Listening port, or None if failed
        
    Example:
        >>> port = connect_vip_with_config(
        ...     token='your_token',
        ...     server_list=['115.231.218.73:55310'],
        ...     init_markets=['SH', 'SZ', 'BJ']
        ... )
    """
    try:
        # Set data directory
        xtdc.set_data_home_dir(data_dir)
        
        # Set token
        xtdc.set_token(token)
        
        # Set connection pool
        xtdc.set_allow_optmize_address(server_list)
        
        # Set K-line mirror markets
        if enable_kline_mirror:
            xtdc.set_kline_mirror_markets(init_markets)
        
        # Set markets to initialize
        xtdc.set_init_markets(init_markets)
        
        # Initialize without starting local service
        xtdc.init(start_local_service=False)
        
        # Listen on port range
        listen_port = xtdc.listen(port=(58620, 58650))
        
        # Connect xtdata
        xtdata.connect(port=listen_port)
        
        print(f'VIP server connected with markets: {init_markets}')
        return listen_port
        
    except Exception as e:
        print(f'Error connecting to VIP server: {e}')
        return None


def set_vip_token(token: str) -> bool:
    """
    Set VIP token for authentication
    
    Args:
        token: VIP token string
        
    Returns:
        bool: True if successful
        
    Example:
        >>> set_vip_token('your_vip_token')
        True
    """
    try:
        xtdc.set_token(token)
        return True
    except Exception as e:
        print(f'Error setting VIP token: {e}')
        return False


def set_connection_pool(server_list: List[str]) -> bool:
    """
    Set connection pool for server optimization
    
    Args:
        server_list: List of server addresses
        
    Returns:
        bool: True if successful
        
    Example:
        >>> servers = ['115.231.218.73:55310', '115.231.218.79:55310']
        >>> set_connection_pool(servers)
        True
    """
    try:
        xtdc.set_allow_optmize_address(server_list)
        return True
    except Exception as e:
        print(f'Error setting connection pool: {e}')
        return False


def enable_kline_mirror(markets: Optional[List[str]] = None) -> bool:
    """
    Enable K-line mirror for real-time K-line data
    
    Args:
        markets: List of markets to enable (optional)
        
    Returns:
        bool: True if successful
        
    Example:
        >>> enable_kline_mirror(['SH', 'SZ', 'BJ'])
        True
    """
    try:
        xtdc.set_kline_mirror_enabled(True)
        if markets:
            xtdc.set_kline_mirror_markets(markets)
        return True
    except Exception as e:
        print(f'Error enabling K-line mirror: {e}')
        return False


def get_server_status() -> dict:
    """
    Get current quote server connection status
    
    Returns:
        dict: Server status information
        
    Example:
        >>> status = get_server_status()
        >>> for server, info in status.items():
        ...     print(f'{server}: {info}')
    """
    try:
        return xtdata.get_quote_server_status()
    except Exception as e:
        print(f'Error getting server status: {e}')
        return {}


def disconnect_vip() -> bool:
    """
    Disconnect from VIP server
    
    Returns:
        bool: True if successful
        
    Example:
        >>> disconnect_vip()
        True
    """
    try:
        # Note: xtdata doesn't have explicit disconnect method
        # Connection is managed by the underlying system
        print('VIP connection will be closed when program exits')
        return True
    except Exception as e:
        print(f'Error disconnecting: {e}')
        return False
