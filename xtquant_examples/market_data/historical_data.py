"""
Historical Data Module

This module provides functions for downloading historical market data,
including price data, financial data, and sector data.
"""

from typing import List, Optional
from xtquant import xtdata


def download_history_data(
    stock_code: str,
    period: str = '1d',
    start_time: str = '',
    end_time: str = '',
    incrementally: bool = True
) -> bool:
    """
    Download historical market data for a stock
    
    This function downloads historical OHLCV (Open, High, Low, Close, Volume)
    data and stores it locally in compressed format.
    
    Args:
        stock_code: Stock code (e.g., '000001.SZ')
        period: Data period ('tick', '1m', '5m', '15m', '30m', '1h', '1d', '1w', '1mon')
        start_time: Start time (format: 'YYYYMMDD' or 'YYYY-MM-DD', empty for all)
        end_time: End time (format: 'YYYYMMDD' or 'YYYY-MM-DD', empty for latest)
        incrementally: Whether to download incrementally (only new data)
        
    Returns:
        bool: True if download successful, False otherwise
        
    Example:
        >>> # Download all daily data incrementally
        >>> download_history_data('000001.SZ', period='1d', incrementally=True)
        True
        
        >>> # Download specific date range
        >>> download_history_data('600000.SH', period='1m', 
        ...                       start_time='20230101', end_time='20231231')
        True
    
    Note:
        - Data is stored locally in compressed format
        - Incremental download is recommended for efficiency
        - First download may take longer as it fetches all historical data
    """
    try:
        print(f'Downloading history data for {stock_code}, period: {period}')
        
        xtdata.download_history_data(
            stock_code=stock_code,
            period=period,
            start_time=start_time,
            end_time=end_time,
            incrementally=incrementally
        )
        
        print(f'Successfully downloaded history data for {stock_code}')
        return True
        
    except Exception as e:
        print(f'Error downloading history data for {stock_code}: {e}')
        return False


def download_history_data_batch(
    stock_codes: List[str],
    period: str = '1d',
    start_time: str = '',
    end_time: str = '',
    incrementally: bool = True
) -> dict:
    """
    Download historical data for multiple stocks
    
    Args:
        stock_codes: List of stock codes
        period: Data period
        start_time: Start time
        end_time: End time
        incrementally: Whether to download incrementally
        
    Returns:
        dict: Dictionary with stock codes as keys and success status as values
        
    Example:
        >>> codes = ['000001.SZ', '600000.SH', '000002.SZ']
        >>> results = download_history_data_batch(codes, period='1d')
        >>> print(f"Success: {sum(results.values())}/{len(codes)}")
    """
    results = {}
    
    for stock_code in stock_codes:
        success = download_history_data(
            stock_code=stock_code,
            period=period,
            start_time=start_time,
            end_time=end_time,
            incrementally=incrementally
        )
        results[stock_code] = success
    
    success_count = sum(results.values())
    print(f'Downloaded {success_count}/{len(stock_codes)} stocks successfully')
    
    return results


def download_financial_data(stock_codes: List[str]) -> bool:
    """
    Download financial data for stocks
    
    Financial data includes balance sheet, income statement, cash flow statement,
    and other fundamental data.
    
    Args:
        stock_codes: List of stock codes
        
    Returns:
        bool: True if download successful
        
    Example:
        >>> codes = ['000001.SZ', '600000.SH']
        >>> download_financial_data(codes)
        True
    
    Note:
        - Financial data is updated quarterly
        - Data includes multiple years of historical financial statements
    """
    try:
        print(f'Downloading financial data for {len(stock_codes)} stocks')
        
        xtdata.download_financial_data(stock_codes)
        
        print('Successfully downloaded financial data')
        return True
        
    except Exception as e:
        print(f'Error downloading financial data: {e}')
        return False


def download_sector_data() -> bool:
    """
    Download sector/industry classification data
    
    This function downloads the latest sector and industry classification
    information for all stocks.
    
    Returns:
        bool: True if download successful
        
    Example:
        >>> download_sector_data()
        True
    
    Note:
        - Sector data includes industry classifications, concept sectors, etc.
        - Should be updated periodically as classifications may change
    """
    try:
        print('Downloading sector data')
        
        xtdata.download_sector_data()
        
        print('Successfully downloaded sector data')
        return True
        
    except Exception as e:
        print(f'Error downloading sector data: {e}')
        return False


def download_all_data(
    stock_codes: List[str],
    periods: Optional[List[str]] = None,
    include_financial: bool = True,
    include_sector: bool = True
) -> dict:
    """
    Download all types of data for stocks
    
    This is a convenience function that downloads multiple types of data
    in one call.
    
    Args:
        stock_codes: List of stock codes
        periods: List of periods to download (default: ['1d'])
        include_financial: Whether to download financial data
        include_sector: Whether to download sector data
        
    Returns:
        dict: Download results for each data type
        
    Example:
        >>> codes = ['000001.SZ', '600000.SH']
        >>> results = download_all_data(
        ...     stock_codes=codes,
        ...     periods=['1d', '1m'],
        ...     include_financial=True,
        ...     include_sector=True
        ... )
        >>> print(results)
    """
    if periods is None:
        periods = ['1d']
    
    results = {
        'history': {},
        'financial': False,
        'sector': False
    }
    
    # Download historical data for each period
    for period in periods:
        print(f'\nDownloading {period} data...')
        period_results = download_history_data_batch(
            stock_codes=stock_codes,
            period=period,
            incrementally=True
        )
        results['history'][period] = period_results
    
    # Download financial data
    if include_financial:
        print('\nDownloading financial data...')
        results['financial'] = download_financial_data(stock_codes)
    
    # Download sector data
    if include_sector:
        print('\nDownloading sector data...')
        results['sector'] = download_sector_data()
    
    return results


def get_download_status(stock_code: str, period: str = '1d') -> dict:
    """
    Check download status for a stock
    
    Args:
        stock_code: Stock code
        period: Data period
        
    Returns:
        dict: Status information including data availability
        
    Example:
        >>> status = get_download_status('000001.SZ', '1d')
        >>> print(f"Data available: {status['has_data']}")
    """
    try:
        # Try to get data to check if it exists
        data = xtdata.get_market_data(
            field_list=['close'],
            stock_list=[stock_code],
            period=period,
            count=1
        )
        
        has_data = not data.empty if hasattr(data, 'empty') else bool(data)
        
        return {
            'stock_code': stock_code,
            'period': period,
            'has_data': has_data,
            'data_points': len(data) if has_data else 0
        }
        
    except Exception as e:
        return {
            'stock_code': stock_code,
            'period': period,
            'has_data': False,
            'error': str(e)
        }

