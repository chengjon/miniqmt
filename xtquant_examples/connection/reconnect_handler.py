"""
Reconnect Handler Module

This module provides automatic reconnection handling for XtQuant trading connections.
"""

from typing import Optional, Tuple
from xtquant.xttrader import XtQuantTrader
from xtquant.xttype import StockAccount
from .session_manager import try_connect_with_session_range, generate_session_range


class ReconnectHandler:
    """
    Handles automatic reconnection for trading connections
    
    Example:
        >>> handler = ReconnectHandler('D:\\qmt\\userdata', (100, 200))
        >>> trader = handler.connect(account)
        >>> if not handler.is_connected():
        ...     trader = handler.reconnect(account)
    """
    
    def __init__(self, path: str, session_range: Tuple[int, int]):
        """
        Initialize reconnect handler
        
        Args:
            path: Path to QMT userdata directory
            session_range: Tuple of (start, end) for session ID range
        """
        self.path = path
        self.session_range = session_range
        self.trader: Optional[XtQuantTrader] = None
        self.account: Optional[StockAccount] = None
        self._connected = False
    
    def connect(self, account: StockAccount, callback: Optional[any] = None) -> Optional[XtQuantTrader]:
        """
        Attempt to connect with session range
        
        Args:
            account: StockAccount object
            callback: Callback handler
            
        Returns:
            XtQuantTrader: Connected trader instance or None
        """
        session_ids = generate_session_range(self.session_range[0], self.session_range[1])
        
        self.trader = try_connect_with_session_range(
            path=self.path,
            session_range=session_ids,
            account=account,
            callback=callback
        )
        
        if self.trader:
            self.account = account
            self._connected = True
            return self.trader
        else:
            self._connected = False
            return None
    
    def reconnect(self, account: Optional[StockAccount] = None, callback: Optional[any] = None) -> Optional[XtQuantTrader]:
        """
        Attempt to reconnect
        
        Args:
            account: StockAccount object (uses stored account if None)
            callback: Callback handler
            
        Returns:
            XtQuantTrader: Connected trader instance or None
        """
        if account is None:
            account = self.account
        
        if account is None:
            print('No account specified for reconnection')
            return None
        
        print('Attempting to reconnect...')
        return self.connect(account, callback)
    
    def is_connected(self) -> bool:
        """
        Check if currently connected
        
        Returns:
            bool: True if connected
        """
        return self._connected and self.trader is not None
    
    def set_disconnected(self) -> None:
        """Mark connection as disconnected"""
        self._connected = False
    
    def get_trader(self) -> Optional[XtQuantTrader]:
        """
        Get current trader instance
        
        Returns:
            XtQuantTrader: Current trader or None
        """
        return self.trader if self._connected else None
