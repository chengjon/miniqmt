"""
Validators Module

This module provides input validation functions for XtQuant examples,
ensuring data integrity before making API calls.
"""

import re
from typing import Union, List


def validate_stock_code(stock_code: str) -> bool:
    """
    Validate stock code format
    
    Stock code format: 6 digits/letters + '.' + 2-3 uppercase letters
    Examples: 600000.SH, 000001.SZ, 513130.SH, sc2403.INE
    
    Args:
        stock_code: Stock code to validate
        
    Returns:
        bool: True if valid, False otherwise
        
    Example:
        >>> validate_stock_code("600000.SH")
        True
        >>> validate_stock_code("invalid")
        False
    """
    if not stock_code or not isinstance(stock_code, str):
        return False
    
    # Pattern: 6 alphanumeric characters + dot + 2-3 uppercase letters
    pattern = r'^[A-Z0-9]{6}\.[A-Z]{2,3}$'
    return bool(re.match(pattern, stock_code))


def validate_period(period: str) -> bool:
    """
    Validate period parameter
    
    Valid periods: tick, 1m, 3m, 5m, 15m, 30m, 1h, 1d, 1w, 1mon, 1q, 1hy, 1y
    
    Args:
        period: Period string to validate
        
    Returns:
        bool: True if valid, False otherwise
        
    Example:
        >>> validate_period("1d")
        True
        >>> validate_period("invalid")
        False
    """
    if not period or not isinstance(period, str):
        return False
    
    valid_periods = [
        'tick',
        '1m', '3m', '5m', '15m', '30m',
        '1h',
        '1d',
        '1w',
        '1mon',
        '1q',
        '1hy',
        '1y'
    ]
    
    return period in valid_periods


def validate_volume(volume: int) -> bool:
    """
    Validate order volume
    
    For stocks: must be positive and multiple of 100 (1 lot = 100 shares)
    
    Args:
        volume: Order volume to validate
        
    Returns:
        bool: True if valid, False otherwise
        
    Example:
        >>> validate_volume(100)
        True
        >>> validate_volume(50)
        False
        >>> validate_volume(-100)
        False
    """
    if not isinstance(volume, int):
        return False
    
    # Must be positive and multiple of 100
    return volume > 0 and volume % 100 == 0


def validate_price(price: float) -> bool:
    """
    Validate price value
    
    Price must be non-negative (can be 0 for market orders, -1 for latest price)
    
    Args:
        price: Price to validate
        
    Returns:
        bool: True if valid, False otherwise
        
    Example:
        >>> validate_price(10.5)
        True
        >>> validate_price(-1)  # Latest price indicator
        True
        >>> validate_price(-10)
        False
    """
    if not isinstance(price, (int, float)):
        return False
    
    # Allow -1 for latest price, 0 for market orders, or positive values
    return price == -1 or price >= 0


def validate_account_id(account_id: str) -> bool:
    """
    Validate account ID format
    
    Account ID should be a non-empty string
    
    Args:
        account_id: Account ID to validate
        
    Returns:
        bool: True if valid, False otherwise
        
    Example:
        >>> validate_account_id("2000128")
        True
        >>> validate_account_id("")
        False
    """
    return bool(account_id and isinstance(account_id, str))


def validate_account_type(account_type: str) -> bool:
    """
    Validate account type
    
    Valid types: STOCK, CREDIT, FUTURE
    
    Args:
        account_type: Account type to validate
        
    Returns:
        bool: True if valid, False otherwise
        
    Example:
        >>> validate_account_type("STOCK")
        True
        >>> validate_account_type("INVALID")
        False
    """
    if not account_type or not isinstance(account_type, str):
        return False
    
    valid_types = ['STOCK', 'CREDIT', 'FUTURE']
    return account_type.upper() in valid_types


def validate_market(market: str) -> bool:
    """
    Validate market code
    
    Valid markets: SH, SZ, BJ, DF, GF, IF, SF, ZF, INE, SHO, SZO
    
    Args:
        market: Market code to validate
        
    Returns:
        bool: True if valid, False otherwise
        
    Example:
        >>> validate_market("SH")
        True
        >>> validate_market("INVALID")
        False
    """
    if not market or not isinstance(market, str):
        return False
    
    valid_markets = ['SH', 'SZ', 'BJ', 'DF', 'GF', 'IF', 'SF', 'ZF', 'INE', 'SHO', 'SZO']
    return market.upper() in valid_markets


def validate_date_string(date_str: str) -> bool:
    """
    Validate date string format
    
    Valid formats: YYYYMMDD, YYYY-MM-DD, empty string
    
    Args:
        date_str: Date string to validate
        
    Returns:
        bool: True if valid, False otherwise
        
    Example:
        >>> validate_date_string("20230101")
        True
        >>> validate_date_string("2023-01-01")
        True
        >>> validate_date_string("")
        True
        >>> validate_date_string("invalid")
        False
    """
    if not isinstance(date_str, str):
        return False
    
    # Empty string is valid (means no date filter)
    if not date_str:
        return True
    
    # YYYYMMDD format
    if re.match(r'^\d{8}$', date_str):
        year = int(date_str[:4])
        month = int(date_str[4:6])
        day = int(date_str[6:8])
        return 1900 <= year <= 2100 and 1 <= month <= 12 and 1 <= day <= 31
    
    # YYYY-MM-DD format
    if re.match(r'^\d{4}-\d{2}-\d{2}$', date_str):
        parts = date_str.split('-')
        year = int(parts[0])
        month = int(parts[1])
        day = int(parts[2])
        return 1900 <= year <= 2100 and 1 <= month <= 12 and 1 <= day <= 31
    
    return False


def validate_session_id(session_id: int) -> bool:
    """
    Validate session ID
    
    Session ID must be a positive integer
    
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


def validate_stock_codes(stock_codes: List[str]) -> bool:
    """
    Validate a list of stock codes
    
    Args:
        stock_codes: List of stock codes to validate
        
    Returns:
        bool: True if all codes are valid, False otherwise
        
    Example:
        >>> validate_stock_codes(["600000.SH", "000001.SZ"])
        True
        >>> validate_stock_codes(["600000.SH", "invalid"])
        False
    """
    if not isinstance(stock_codes, list):
        return False
    
    if not stock_codes:  # Empty list is invalid
        return False
    
    return all(validate_stock_code(code) for code in stock_codes)


def validate_fields(fields: List[str]) -> bool:
    """
    Validate market data field names
    
    Valid fields: open, high, low, close, volume, amount, etc.
    
    Args:
        fields: List of field names to validate
        
    Returns:
        bool: True if all fields are valid, False otherwise
        
    Example:
        >>> validate_fields(["open", "close"])
        True
        >>> validate_fields([])
        False
    """
    if not isinstance(fields, list):
        return False
    
    if not fields:  # Empty list is invalid
        return False
    
    valid_fields = [
        'open', 'high', 'low', 'close',
        'volume', 'amount',
        'preClose', 'settle', 'preSettle',
        'openInt', 'preOpenInt',
        'upperLimit', 'lowerLimit',
        'pctChg'
    ]
    
    return all(field in valid_fields for field in fields)


def validate_dividend_type(dividend_type: str) -> bool:
    """
    Validate dividend adjustment type
    
    Valid types: none, front, back
    
    Args:
        dividend_type: Dividend type to validate
        
    Returns:
        bool: True if valid, False otherwise
        
    Example:
        >>> validate_dividend_type("none")
        True
        >>> validate_dividend_type("invalid")
        False
    """
    if not dividend_type or not isinstance(dividend_type, str):
        return False
    
    valid_types = ['none', 'front', 'back']
    return dividend_type.lower() in valid_types
