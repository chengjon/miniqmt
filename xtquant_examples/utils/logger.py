"""
Logger Module

This module provides logging utilities for XtQuant examples,
including structured logging for orders, trades, and system events.
"""

import logging
import sys
from pathlib import Path
from typing import Any, Optional
from datetime import datetime


def setup_logger(
    name: str,
    log_file: str = '',
    level: int = logging.INFO,
    format_string: Optional[str] = None
) -> logging.Logger:
    """
    Set up a logger with console and optional file output
    
    Args:
        name: Logger name
        log_file: Path to log file (empty string for console only)
        level: Logging level (e.g., logging.INFO, logging.DEBUG)
        format_string: Custom format string (optional)
        
    Returns:
        logging.Logger: Configured logger instance
        
    Example:
        >>> logger = setup_logger('my_strategy', 'logs/strategy.log', logging.DEBUG)
        >>> logger.info('Strategy started')
    """
    logger = logging.getLogger(name)
    logger.setLevel(level)
    
    # Remove existing handlers to avoid duplicates
    logger.handlers.clear()
    
    # Default format
    if format_string is None:
        format_string = '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    
    formatter = logging.Formatter(format_string)
    
    # Console handler
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setLevel(level)
    console_handler.setFormatter(formatter)
    logger.addHandler(console_handler)
    
    # File handler (if log_file is specified)
    if log_file:
        # Create log directory if it doesn't exist
        log_path = Path(log_file)
        log_path.parent.mkdir(parents=True, exist_ok=True)
        
        file_handler = logging.FileHandler(log_file, encoding='utf-8')
        file_handler.setLevel(level)
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)
    
    return logger


def log_order(order: Any, logger: Optional[logging.Logger] = None) -> None:
    """
    Log order information in a structured format
    
    Args:
        order: XtOrder object or order dictionary
        logger: Logger instance (uses default if None)
        
    Example:
        >>> log_order(order, logger)
    """
    if logger is None:
        logger = logging.getLogger(__name__)
    
    try:
        # Extract order information
        if hasattr(order, '__dict__'):
            # XtOrder object
            order_info = {
                'order_id': getattr(order, 'order_id', 'N/A'),
                'stock_code': getattr(order, 'stock_code', 'N/A'),
                'order_type': getattr(order, 'order_type', 'N/A'),
                'order_volume': getattr(order, 'order_volume', 0),
                'price': getattr(order, 'price', 0),
                'order_status': getattr(order, 'order_status', 'N/A'),
                'order_time': getattr(order, 'order_time', 'N/A'),
                'strategy_name': getattr(order, 'strategy_name', ''),
                'order_remark': getattr(order, 'order_remark', '')
            }
        else:
            # Dictionary
            order_info = order
        
        logger.info(
            f"ORDER | ID: {order_info.get('order_id')} | "
            f"Code: {order_info.get('stock_code')} | "
            f"Type: {order_info.get('order_type')} | "
            f"Volume: {order_info.get('order_volume')} | "
            f"Price: {order_info.get('price')} | "
            f"Status: {order_info.get('order_status')} | "
            f"Strategy: {order_info.get('strategy_name')} | "
            f"Remark: {order_info.get('order_remark')}"
        )
    except Exception as e:
        logger.error(f"Error logging order: {e}")


def log_trade(trade: Any, logger: Optional[logging.Logger] = None) -> None:
    """
    Log trade information in a structured format
    
    Args:
        trade: XtTrade object or trade dictionary
        logger: Logger instance (uses default if None)
        
    Example:
        >>> log_trade(trade, logger)
    """
    if logger is None:
        logger = logging.getLogger(__name__)
    
    try:
        # Extract trade information
        if hasattr(trade, '__dict__'):
            # XtTrade object
            trade_info = {
                'order_id': getattr(trade, 'order_id', 'N/A'),
                'stock_code': getattr(trade, 'stock_code', 'N/A'),
                'traded_id': getattr(trade, 'traded_id', 'N/A'),
                'traded_volume': getattr(trade, 'traded_volume', 0),
                'traded_price': getattr(trade, 'traded_price', 0),
                'traded_time': getattr(trade, 'traded_time', 'N/A'),
                'offset_flag': getattr(trade, 'offset_flag', 'N/A'),
                'order_remark': getattr(trade, 'order_remark', '')
            }
        else:
            # Dictionary
            trade_info = trade
        
        logger.info(
            f"TRADE | ID: {trade_info.get('traded_id')} | "
            f"OrderID: {trade_info.get('order_id')} | "
            f"Code: {trade_info.get('stock_code')} | "
            f"Volume: {trade_info.get('traded_volume')} | "
            f"Price: {trade_info.get('traded_price')} | "
            f"Direction: {trade_info.get('offset_flag')} | "
            f"Time: {trade_info.get('traded_time')} | "
            f"Remark: {trade_info.get('order_remark')}"
        )
    except Exception as e:
        logger.error(f"Error logging trade: {e}")


def log_connection(status: str, details: str = '', logger: Optional[logging.Logger] = None) -> None:
    """
    Log connection status
    
    Args:
        status: Connection status (e.g., 'connected', 'disconnected', 'reconnecting')
        details: Additional details
        logger: Logger instance (uses default if None)
        
    Example:
        >>> log_connection('connected', 'VIP server 115.231.218.73:55310')
    """
    if logger is None:
        logger = logging.getLogger(__name__)
    
    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    logger.info(f"CONNECTION | Status: {status} | Details: {details} | Time: {timestamp}")


def log_error(error: Exception, context: str = '', logger: Optional[logging.Logger] = None) -> None:
    """
    Log error with context
    
    Args:
        error: Exception object
        context: Context description
        logger: Logger instance (uses default if None)
        
    Example:
        >>> try:
        ...     risky_operation()
        ... except Exception as e:
        ...     log_error(e, 'Failed to place order')
    """
    if logger is None:
        logger = logging.getLogger(__name__)
    
    error_msg = f"ERROR | Context: {context} | Type: {type(error).__name__} | Message: {str(error)}"
    logger.error(error_msg, exc_info=True)


def log_performance(operation: str, duration: float, logger: Optional[logging.Logger] = None) -> None:
    """
    Log performance metrics
    
    Args:
        operation: Operation name
        duration: Duration in seconds
        logger: Logger instance (uses default if None)
        
    Example:
        >>> import time
        >>> start = time.time()
        >>> # ... do something ...
        >>> log_performance('data_download', time.time() - start)
    """
    if logger is None:
        logger = logging.getLogger(__name__)
    
    logger.debug(f"PERFORMANCE | Operation: {operation} | Duration: {duration:.4f}s")


# Default logger instance
_default_logger: Optional[logging.Logger] = None


def get_default_logger() -> logging.Logger:
    """
    Get or create default logger instance
    
    Returns:
        logging.Logger: Default logger instance
    """
    global _default_logger
    if _default_logger is None:
        _default_logger = setup_logger('xtquant_examples')
    return _default_logger


def set_log_level(level: int, logger: Optional[logging.Logger] = None) -> None:
    """
    Set logging level
    
    Args:
        level: Logging level (e.g., logging.DEBUG, logging.INFO)
        logger: Logger instance (uses default if None)
    """
    if logger is None:
        logger = get_default_logger()
    logger.setLevel(level)
    for handler in logger.handlers:
        handler.setLevel(level)
