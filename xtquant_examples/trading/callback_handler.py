"""
Trading Callback Handler Module

WARNING: This module handles real trading callbacks. Use with caution in live trading.

This module provides callback handler classes for trading events.
Callbacks should be kept simple and delegate complex logic to other modules.
"""

import datetime
from xtquant.xttrader import XtQuantTraderCallback


class TradingCallbackHandler(XtQuantTraderCallback):
    """
    Trading callback handler
    
    This class handles trading callbacks from XtQuantTrader.
    Keep callback methods simple - they should only log events and
    delegate complex business logic to other modules.
    
    Example:
        >>> callback = TradingCallbackHandler()
        >>> trader.register_callback(callback)
    """
    
    def __init__(self, logger=None):
        """
        Initialize callback handler
        
        Args:
            logger: Optional logger instance for logging events
        """
        super().__init__()
        self.logger = logger
        self._log_prefix = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    
    def _log(self, message: str):
        """Internal logging helper"""
        if self.logger:
            self.logger.info(message)
        else:
            print(f"[{self._log_prefix}] {message}")
    
    def on_disconnected(self):
        """
        Connection disconnected callback
        
        Called when trading connection is lost.
        """
        self._log('交易连接断开 | Trading connection disconnected')
    
    def on_stock_order(self, order):
        """
        Order callback
        
        Called when order status changes.
        
        Args:
            order: XtOrder object containing order information
        """
        self._log(
            f'委托回调 | Order callback: '
            f'ID={order.order_id}, '
            f'Code={order.stock_code}, '
            f'Status={order.order_status}, '
            f'Remark={order.order_remark}'
        )
    
    def on_stock_trade(self, trade):
        """
        Trade callback
        
        Called when a trade is executed.
        
        Args:
            trade: XtTrade object containing trade information
        """
        self._log(
            f'成交回调 | Trade callback: '
            f'ID={trade.traded_id}, '
            f'Code={trade.stock_code}, '
            f'Volume={trade.traded_volume}, '
            f'Price={trade.traded_price}, '
            f'Direction={trade.offset_flag}'
        )
    
    def on_order_error(self, order_error):
        """
        Order error callback
        
        Called when an order fails.
        
        Args:
            order_error: XtOrderError object
        """
        self._log(
            f'委托失败 | Order error: '
            f'ID={order_error.order_id}, '
            f'Error={order_error.error_msg}, '
            f'Remark={order_error.order_remark}'
        )
    
    def on_cancel_error(self, cancel_error):
        """
        Cancel error callback
        
        Called when order cancellation fails.
        
        Args:
            cancel_error: XtCancelError object
        """
        self._log(
            f'撤单失败 | Cancel error: '
            f'ID={cancel_error.order_id}, '
            f'Error={cancel_error.error_msg}'
        )
    
    def on_order_stock_async_response(self, response):
        """
        Async order response callback
        
        Called when async order request is processed.
        
        Args:
            response: XtOrderResponse object
        """
        self._log(
            f'异步下单响应 | Async order response: '
            f'Seq={response.seq}, '
            f'OrderID={response.order_id}, '
            f'Remark={response.order_remark}'
        )
    
    def on_cancel_order_stock_async_response(self, response):
        """
        Async cancel response callback
        
        Args:
            response: XtCancelOrderResponse object
        """
        self._log(
            f'异步撤单响应 | Async cancel response: '
            f'Seq={response.seq}, '
            f'OrderID={response.order_id}'
        )
    
    def on_account_status(self, status):
        """
        Account status callback
        
        Called when account status changes.
        
        Args:
            status: XtAccountStatus object
        """
        self._log(
            f'账户状态变化 | Account status: '
            f'Account={status.account_id}, '
            f'Status={status.status}'
        )
