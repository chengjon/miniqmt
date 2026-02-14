"""
Connection Pool Module

This module provides connection pool management for XtQuant servers.
"""

from typing import List
from xtquant import xtdatacenter as xtdc
from xtquant import xtdata


def set_connection_pool(server_list: List[str]) -> bool:
    """
    Set connection pool for server optimization
    
    Args:
        server_list: List of server addresses (format: 'ip:port')
        
    Returns:
        bool: True if successful
        
    Example:
        >>> servers = ['115.231.218.73:55310', '115.231.218.79:55310']
        >>> set_connection_pool(servers)
    """
    try:
        xtdc.set_allow_optmize_address(server_list)
        print(f'Connection pool set with {len(server_list)} servers')
        return True
    except Exception as e:
        print(f'Error setting connection pool: {e}')
        return False


def init_connection(
    markets: List[str],
    data_dir: str = 'data',
    port_range: tuple = (58620, 58650)
) -> int:
    """
    Initialize connection with specified markets
    
    Args:
        markets: List of markets to initialize
        data_dir: Data directory path
        port_range: Port range for listening
        
    Returns:
        int: Listening port number
        
    Example:
        >>> port = init_connection(['SH', 'SZ', 'BJ'])
    """
    try:
        # Set data directory
        xtdc.set_data_home_dir(data_dir)
        
        # Set markets to initialize
        xtdc.set_init_markets(markets)
        
        # Initialize
        xtdc.init(start_local_service=False)
        
        # Listen on port
        listen_port = xtdc.listen(port=port_range)
        
        # Connect xtdata
        xtdata.connect(port=listen_port)
        
        print(f'Connection initialized on port {listen_port}')
        print(f'Markets: {markets}')
        
        return listen_port
        
    except Exception as e:
        print(f'Error initializing connection: {e}')
        return 0
