"""
Session Manager Module

This module provides session ID management and connection retry logic
for XtQuant trading connections.
"""

import time
import random
from typing import Optional, List, Tuple
from xtquant.xttrader import XtQuantTrader
from xtquant.xttype import StockAccount


def generate_session_id() -> int:
    """
    Generate a unique session ID based on current timestamp
    
    Returns:
        int: Session ID (timestamp-based)
        
    Example:
        >>> session_id = generate_session_id()
        >>> print(session_id)
        1704067200
    """
    return int(time.time())


def try_connect_with_session_range(
    path: str,
    session_range: List[int],
    account: Optional[StockAccount] = None,
    callback: Optional[any] = None
) -> Optional[XtQuantTrader]:
    """
    Try to connect with a range of session IDs
    
    This function attempts to establish a trading connection by trying
    different session IDs from the provided range. It's useful when
    previous session IDs might still be in use.
    
    Args:
        path: Path to QMT client userdata directory
        session_range: List of session IDs to try
        account: StockAccount object (optional, for subscription)
        callback: Callback handler (optional)
        
    Returns:
        XtQuantTrader: Connected trader instance, or None if all attempts failed
        
    Example:
        >>> session_ids = list(range(100, 120))
        >>> trader = try_connect_with_session_range(
        ...     path='D:\\qmt\\userdata',
        ...     session_range=session_ids,
        ...     account=StockAccount('2000128')
        ... )
    """
    # Shuffle session IDs to avoid conflicts
    shuffled_ids = session_range.copy()
    random.shuffle(shuffled_ids)
    
    for session_id in shuffled_ids:
        try:
            # Create trader instance
            trader = XtQuantTrader(path, session_id)
            
            # Register callback if provided
            if callback:
                trader.register_callback(callback)
            
            # Start trader
            trader.start()
            
            # Attempt connection
            connect_result = trader.connect()
            
            if connect_result == 0:
                # Connection successful
                print(f'Connection successful with session_id: {session_id}')
                
                # Subscribe to account if provided
                if account:
                    subscribe_result = trader.subscribe(account)
                    if subscribe_result != 0:
                        print(f'Warning: Account subscription failed: {subscribe_result}')
                
                return trader
            else:
                print(f'Connection failed with session_id: {session_id}, result: {connect_result}')
                # Clean up failed trader
                try:
                    trader.stop()
                except:
                    pass
                
        except Exception as e:
            print(f'Error with session_id {session_id}: {e}')
            continue
    
    # All attempts failed
    print('All session IDs exhausted, connection failed')
    return None


def create_trader(
    path: str,
    session_id: int,
    account: Optional[StockAccount] = None,
    callback: Optional[any] = None
) -> Optional[XtQuantTrader]:
    """
    Create and connect a trader instance with specified session ID
    
    Args:
        path: Path to QMT client userdata directory
        session_id: Session ID to use
        account: StockAccount object (optional, for subscription)
        callback: Callback handler (optional)
        
    Returns:
        XtQuantTrader: Connected trader instance, or None if connection failed
        
    Example:
        >>> trader = create_trader(
        ...     path='D:\\qmt\\userdata',
        ...     session_id=12345,
        ...     account=StockAccount('2000128')
        ... )
    """
    try:
        # Create trader instance
        trader = XtQuantTrader(path, session_id)
        
        # Register callback if provided
        if callback:
            trader.register_callback(callback)
        
        # Start trader
        trader.start()
        
        # Attempt connection
        connect_result = trader.connect()
        
        if connect_result == 0:
            print(f'Connection successful with session_id: {session_id}')
            
            # Subscribe to account if provided
            if account:
                subscribe_result = trader.subscribe(account)
                if subscribe_result != 0:
                    print(f'Warning: Account subscription failed: {subscribe_result}')
            
            return trader
        else:
            print(f'Connection failed, result: {connect_result}')
            return None
            
    except Exception as e:
        print(f'Error creating trader: {e}')
        return None


def generate_session_range(start: int = 100, end: int = 200) -> List[int]:
    """
    Generate a list of session IDs within a range
    
    Args:
        start: Start of range (inclusive)
        end: End of range (exclusive)
        
    Returns:
        List[int]: List of session IDs
        
    Example:
        >>> session_ids = generate_session_range(100, 110)
        >>> print(len(session_ids))
        10
    """
    return list(range(start, end))


def validate_session_id(session_id: int) -> bool:
    """
    Validate session ID
    
    Args:
        session_id: Session ID to validate
        
    Returns:
        bool: True if valid, False otherwise
        
    Example:
        >>> validate_session_id(12345)
        True
        >>> validate_session_id(-1)
        False
    """
    return isinstance(session_id, int) and session_id > 0


def get_available_session_id(
    path: str,
    start: int = 100,
    end: int = 200,
    max_attempts: int = 10
) -> Optional[int]:
    """
    Find an available session ID by testing connections
    
    Args:
        path: Path to QMT client userdata directory
        start: Start of session ID range
        end: End of session ID range
        max_attempts: Maximum number of attempts
        
    Returns:
        int: Available session ID, or None if none found
        
    Example:
        >>> session_id = get_available_session_id('D:\\qmt\\userdata')
        >>> if session_id:
        ...     print(f'Found available session ID: {session_id}')
    """
    session_ids = generate_session_range(start, end)
    random.shuffle(session_ids)
    
    for i, session_id in enumerate(session_ids[:max_attempts]):
        try:
            trader = XtQuantTrader(path, session_id)
            trader.start()
            result = trader.connect()
            
            if result == 0:
                # Found available session ID
                trader.stop()
                return session_id
            else:
                # Try next session ID
                try:
                    trader.stop()
                except:
                    pass
                    
        except Exception:
            continue
    
    return None
