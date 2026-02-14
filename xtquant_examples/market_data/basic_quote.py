"""
Basic Quote Module

This module provides basic market data retrieval functions.
"""

from typing import List, Dict
import pandas as pd
from xtquant import xtdata


def get_market_data(
    fields: List[str],
    stock_codes: List[str],
    period: str = '1d',
    start_time: str = '',
    end_time: str = '',
    count: int = -1,
    dividend_type: str = 'none'
) -> pd.DataFrame:
    """
    Get market data for specified stocks
    
    Args:
        fields: Field list (e.g., ['open', 'high', 'low', 'close', 'volume'])
        stock_codes: Stock code list
        period: Period ('1d', '1m', '5m', etc.)
        start_time: Start time (format: 'YYYYMMDD' or 'YYYY-MM-DD')
        end_time: End time
        count: Number of bars (-1 for all)
        dividend_type: Dividend adjustment ('none', 'front', 'back')
        
    Returns:
        pd.DataFrame: Market data
        
    Example:
        >>> data = get_market_data(
        ...     fields=['open', 'close'],
        ...     stock_codes=['000001.SZ'],
        ...     period='1d'
        ... )
    """
    try:
        return xtdata.get_market_data(
            field_list=fields,
            stock_list=stock_codes,
            period=period,
            start_time=start_time,
            end_time=end_time,
            count=count,
            dividend_type=dividend_type
        )
    except Exception as e:
        print(f'Error getting market data: {e}')
        return pd.DataFrame()


def get_market_data_ex(
    fields: List[str],
    stock_codes: List[str],
    period: str = '1d',
    start_time: str = '',
    end_time: str = '',
    count: int = -1
) -> Dict:
    """
    Get market data in extended format
    
    Args:
        fields: Field list (empty list for all fields)
        stock_codes: Stock code list
        period: Period
        start_time: Start time
        end_time: End time
        count: Number of bars
        
    Returns:
        Dict: Market data dictionary
        
    Example:
        >>> data = get_market_data_ex(
        ...     fields=[],
        ...     stock_codes=['000001.SZ'],
        ...     period='1d'
        ... )
    """
    try:
        return xtdata.get_market_data_ex(
            field_list=fields,
            stock_list=stock_codes,
            period=period,
            start_time=start_time,
            end_time=end_time,
            count=count
        )
    except Exception as e:
        print(f'Error getting market data ex: {e}')
        return {}


def get_full_tick(stock_codes: List[str]) -> Dict[str, Dict]:
    """
    Get full tick data (snapshot)
    
    Args:
        stock_codes: Stock code list
        
    Returns:
        Dict: Full tick data dictionary
        
    Example:
        >>> tick = get_full_tick(['000001.SZ'])
        >>> print(tick['000001.SZ']['lastPrice'])
    """
    try:
        return xtdata.get_full_tick(stock_codes)
    except Exception as e:
        print(f'Error getting full tick: {e}')
        return {}


def get_instrument_detail(stock_code: str) -> Dict:
    """
    Get instrument detail information
    
    Args:
        stock_code: Stock code
        
    Returns:
        Dict: Instrument detail data
        
    Example:
        >>> detail = get_instrument_detail('000001.SZ')
        >>> print(detail['InstrumentName'])
    """
    try:
        return xtdata.get_instrument_detail(stock_code)
    except Exception as e:
        print(f'Error getting instrument detail: {e}')
        return {}
