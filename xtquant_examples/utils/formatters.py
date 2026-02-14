"""
Formatters Module

This module provides data formatting functions for XtQuant examples,
including datetime, price, and volume formatting.
"""

from datetime import datetime
from typing import Union


def format_datetime(dt: Union[datetime, str, int], format_str: str = '%Y-%m-%d %H:%M:%S') -> str:
    """
    Format datetime to string
    
    Args:
        dt: Datetime object, timestamp, or datetime string
        format_str: Output format string
        
    Returns:
        str: Formatted datetime string
        
    Example:
        >>> from datetime import datetime
        >>> dt = datetime(2023, 1, 1, 12, 30, 45)
        >>> format_datetime(dt)
        '2023-01-01 12:30:45'
        >>> format_datetime(dt, '%Y%m%d')
        '20230101'
    """
    if isinstance(dt, datetime):
        return dt.strftime(format_str)
    elif isinstance(dt, (int, float)):
        # Assume timestamp
        return datetime.fromtimestamp(dt).strftime(format_str)
    elif isinstance(dt, str):
        # Try to parse and reformat
        try:
            # Try common formats
            for fmt in ['%Y-%m-%d %H:%M:%S', '%Y%m%d', '%Y-%m-%d', '%Y%m%d%H%M%S']:
                try:
                    parsed_dt = datetime.strptime(dt, fmt)
                    return parsed_dt.strftime(format_str)
                except ValueError:
                    continue
            # If no format matches, return as is
            return dt
        except Exception:
            return dt
    else:
        return str(dt)


def format_price(price: float, precision: int = 2) -> str:
    """
    Format price with specified precision
    
    Args:
        price: Price value
        precision: Number of decimal places
        
    Returns:
        str: Formatted price string
        
    Example:
        >>> format_price(10.123456)
        '10.12'
        >>> format_price(10.123456, 4)
        '10.1235'
        >>> format_price(-1)  # Latest price indicator
        'LATEST'
    """
    if price == -1:
        return 'LATEST'
    elif price == 0:
        return 'MARKET'
    else:
        return f'{price:.{precision}f}'


def format_volume(volume: int) -> str:
    """
    Format volume with thousand separators
    
    Args:
        volume: Volume value
        
    Returns:
        str: Formatted volume string
        
    Example:
        >>> format_volume(1000)
        '1,000'
        >>> format_volume(1234567)
        '1,234,567'
    """
    return f'{volume:,}'


def format_percentage(value: float, precision: int = 2) -> str:
    """
    Format value as percentage
    
    Args:
        value: Value to format (e.g., 0.05 for 5%)
        precision: Number of decimal places
        
    Returns:
        str: Formatted percentage string
        
    Example:
        >>> format_percentage(0.05)
        '5.00%'
        >>> format_percentage(0.1234, 3)
        '12.340%'
    """
    return f'{value * 100:.{precision}f}%'


def format_amount(amount: float, precision: int = 2) -> str:
    """
    Format amount with thousand separators
    
    Args:
        amount: Amount value
        precision: Number of decimal places
        
    Returns:
        str: Formatted amount string
        
    Example:
        >>> format_amount(1234567.89)
        '1,234,567.89'
        >>> format_amount(1234567.89, 0)
        '1,234,568'
    """
    return f'{amount:,.{precision}f}'


def format_stock_code(stock_code: str) -> str:
    """
    Format stock code for display
    
    Args:
        stock_code: Stock code (e.g., '600000.SH')
        
    Returns:
        str: Formatted stock code
        
    Example:
        >>> format_stock_code('600000.SH')
        '600000 (SH)'
    """
    if '.' in stock_code:
        code, market = stock_code.split('.')
        return f'{code} ({market})'
    return stock_code


def format_order_status(status: int) -> str:
    """
    Format order status code to readable string
    
    Args:
        status: Order status code
        
    Returns:
        str: Readable status string
        
    Example:
        >>> format_order_status(48)
        'SUBMITTED'
        >>> format_order_status(50)
        'PENDING'
    """
    status_map = {
        48: 'SUBMITTED',      # 已报
        49: 'REJECTED',       # 废单
        50: 'PENDING',        # 未成交
        51: 'PARTIAL',        # 部分成交
        52: 'FILLED',         # 全部成交
        53: 'CANCELING',      # 撤单中
        54: 'PARTIAL_CANCEL', # 部成部撤
        55: 'CANCELED',       # 已撤单
        56: 'UNKNOWN'         # 未知
    }
    return status_map.get(status, f'UNKNOWN({status})')


def format_direction(direction: int) -> str:
    """
    Format direction code to readable string
    
    Args:
        direction: Direction code
        
    Returns:
        str: Readable direction string
        
    Example:
        >>> format_direction(48)
        'BUY'
        >>> format_direction(49)
        'SELL'
    """
    direction_map = {
        48: 'BUY',   # 买入
        49: 'SELL',  # 卖出
        23: 'LONG',  # 多
        24: 'SHORT'  # 空
    }
    return direction_map.get(direction, f'UNKNOWN({direction})')


def format_price_type(price_type: int) -> str:
    """
    Format price type code to readable string
    
    Args:
        price_type: Price type code
        
    Returns:
        str: Readable price type string
        
    Example:
        >>> format_price_type(11)
        'LIMIT'
        >>> format_price_type(42)
        'MARKET'
    """
    price_type_map = {
        11: 'LIMIT',          # 限价
        42: 'MARKET',         # 市价
        43: 'LATEST',         # 最新价
        44: 'BEST_5',         # 五档即成剩撤
        45: 'BEST_5_CONVERT', # 五档即成转限
        46: 'FULL_OR_CANCEL', # 全额成交或撤销
        47: 'IMMEDIATE'       # 立即成交剩余撤销
    }
    return price_type_map.get(price_type, f'UNKNOWN({price_type})')


def format_account_type(account_type: str) -> str:
    """
    Format account type for display
    
    Args:
        account_type: Account type code
        
    Returns:
        str: Formatted account type
        
    Example:
        >>> format_account_type('STOCK')
        'Stock Account'
        >>> format_account_type('CREDIT')
        'Credit Account'
    """
    type_map = {
        'STOCK': 'Stock Account',
        'CREDIT': 'Credit Account',
        'FUTURE': 'Futures Account'
    }
    return type_map.get(account_type.upper(), account_type)


def format_market(market: str) -> str:
    """
    Format market code to full name
    
    Args:
        market: Market code
        
    Returns:
        str: Full market name
        
    Example:
        >>> format_market('SH')
        'Shanghai Stock Exchange'
        >>> format_market('SZ')
        'Shenzhen Stock Exchange'
    """
    market_map = {
        'SH': 'Shanghai Stock Exchange',
        'SZ': 'Shenzhen Stock Exchange',
        'BJ': 'Beijing Stock Exchange',
        'DF': 'Dalian Commodity Exchange',
        'GF': 'Guangzhou Futures Exchange',
        'IF': 'China Financial Futures Exchange',
        'SF': 'Shanghai Futures Exchange',
        'ZF': 'Zhengzhou Commodity Exchange',
        'INE': 'Shanghai International Energy Exchange',
        'SHO': 'Shanghai Stock Options',
        'SZO': 'Shenzhen Stock Options'
    }
    return market_map.get(market.upper(), market)


def format_time_range(start_time: str, end_time: str) -> str:
    """
    Format time range for display
    
    Args:
        start_time: Start time string
        end_time: End time string
        
    Returns:
        str: Formatted time range
        
    Example:
        >>> format_time_range('20230101', '20231231')
        '2023-01-01 to 2023-12-31'
    """
    formatted_start = format_datetime(start_time, '%Y-%m-%d')
    formatted_end = format_datetime(end_time, '%Y-%m-%d')
    return f'{formatted_start} to {formatted_end}'


def truncate_string(text: str, max_length: int = 50, suffix: str = '...') -> str:
    """
    Truncate string to specified length
    
    Args:
        text: Text to truncate
        max_length: Maximum length
        suffix: Suffix to add when truncated
        
    Returns:
        str: Truncated string
        
    Example:
        >>> truncate_string('This is a very long string', 10)
        'This is...'
    """
    if len(text) <= max_length:
        return text
    return text[:max_length - len(suffix)] + suffix
