"""
Server Connection Module

This module provides functions for connecting to specific XtQuant servers
and monitoring connection status.
"""

import time
from typing import Optional, Callable, Dict
from xtquant import xtdata


def connect_specific_server(
    ip: str,
    port: int,
    username: str = '',
    password: str = '',
    callback: Optional[Callable] = None,
    timeout: int = 10
) -> bool:
    """
    Connect to a specific quote server
    
    Args:
        ip: Server IP address
        port: Server port
        username: Username (empty for token-based connection)
        password: Password (empty for token-based connection)
        callback: Connection status callback function
        timeout: Connection timeout in seconds
        
    Returns:
        bool: True if connected successfully
        
    Example:
        >>> def status_callback(data):
        ...     print(f"Connection status: {data.get('status')}")
        >>> connect_specific_server(
        ...     ip='115.231.218.73',
        ...     port=55300,
        ...     callback=status_callback
        ... )
    """
    try:
        # Server info dictionary
        info = {
            "ip": ip,
            "port": port,
            "username": username,
            "pwd": password
        }
        
        # Register connection status callback if provided
        if callback:
            xtdata.watch_quote_server_status(callback)
        
        # Create QuoteServer instance
        qs = xtdata.QuoteServer(info)
        
        # Connect to server
        qs.connect()
        
        # Wait for connection with timeout
        start_time = time.time()
        connected = False
        
        while time.time() - start_time < timeout:
            # Get server status
            server_info = xtdata.get_quote_server_status()
            
            # Check if our server is connected
            for k, v in server_info.items():
                if hasattr(v, 'info'):
                    server_data = v.info
                    if server_data.get('ip') == ip and server_data.get('port') == port:
                        if server_data.get('status') == 'connected':
                            connected = True
                            break
            
            if connected:
                break
                
            time.sleep(0.3)
        
        if connected:
            print(f'Successfully connected to {ip}:{port}')
            return True
        else:
            print(f'Connection timeout for {ip}:{port}')
            return False
            
    except Exception as e:
        print(f'Error connecting to server: {e}')
        return False


def watch_connection_status(callback: Callable) -> bool:
    """
    Register a callback to watch connection status changes
    
    Args:
        callback: Callback function that receives connection status data
        
    Returns:
        bool: True if registration successful
        
    Example:
        >>> def my_callback(data):
        ...     ip = data.get('ip', '')
        ...     status = data.get('status', 'unknown')
        ...     print(f'Server {ip}: {status}')
        >>> watch_connection_status(my_callback)
    """
    try:
        xtdata.watch_quote_server_status(callback)
        return True
    except Exception as e:
        print(f'Error registering connection callback: {e}')
        return False


def get_connection_status() -> Dict:
    """
    Get current connection status for all servers
    
    Returns:
        Dict: Dictionary of server connection information
        
    Example:
        >>> status = get_connection_status()
        >>> for server_id, info in status.items():
        ...     print(f'{server_id}: {info}')
    """
    try:
        return xtdata.get_quote_server_status()
    except Exception as e:
        print(f'Error getting connection status: {e}')
        return {}


def is_server_connected(ip: str, port: int) -> bool:
    """
    Check if a specific server is connected
    
    Args:
        ip: Server IP address
        port: Server port
        
    Returns:
        bool: True if connected
        
    Example:
        >>> if is_server_connected('115.231.218.73', 55300):
        ...     print('Server is connected')
    """
    try:
        server_info = xtdata.get_quote_server_status()
        
        for k, v in server_info.items():
            if hasattr(v, 'info'):
                server_data = v.info
                if (server_data.get('ip') == ip and 
                    server_data.get('port') == port and
                    server_data.get('status') == 'connected'):
                    return True
        
        return False
        
    except Exception as e:
        print(f'Error checking server connection: {e}')
        return False


def disconnect_server(ip: str, port: int) -> bool:
    """
    Disconnect from a specific server
    
    Args:
        ip: Server IP address
        port: Server port
        
    Returns:
        bool: True if disconnection successful
        
    Note:
        XtQuant API doesn't provide explicit disconnect method.
        This function is a placeholder for future implementation.
        
    Example:
        >>> disconnect_server('115.231.218.73', 55300)
    """
    print(f'Note: XtQuant API manages connections automatically')
    print(f'Server {ip}:{port} will disconnect when program exits')
    return True


def create_connection_callback(
    on_connected: Optional[Callable] = None,
    on_disconnected: Optional[Callable] = None
) -> Callable:
    """
    Create a connection status callback with separate handlers
    
    Args:
        on_connected: Function to call when connected
        on_disconnected: Function to call when disconnected
        
    Returns:
        Callable: Callback function for use with watch_connection_status
        
    Example:
        >>> def handle_connect(ip, port):
        ...     print(f'Connected to {ip}:{port}')
        >>> def handle_disconnect(ip, port):
        ...     print(f'Disconnected from {ip}:{port}')
        >>> callback = create_connection_callback(handle_connect, handle_disconnect)
        >>> watch_connection_status(callback)
    """
    def callback(data: Dict):
        ip = data.get('ip', '')
        port = data.get('port', 0)
        status = data.get('status', 'unknown')
        
        if status == 'connected' and on_connected:
            on_connected(ip, port)
        elif status == 'disconnected' and on_disconnected:
            on_disconnected(ip, port)
    
    return callback
