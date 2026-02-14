"""
Instrument Mapping Module

This module provides functions for mapping between different instrument codes,
such as options to futures, and indices to futures.
"""

import re
from typing import List
from xtquant import xtdata


def get_futures_from_option(option_code: str) -> str:
    """
    Get underlying futures contract code from commodity option code
    
    Note: This function does NOT support stock index options and ETF options.
    
    Args:
        option_code: Option code (e.g., 'sc2403C465.INE')
        
    Returns:
        str: Underlying futures contract code (e.g., 'sc2403.INE')
        
    Raises:
        KeyError: If the exchange is not supported
        
    Example:
        >>> futures_code = get_futures_from_option('sc2403C465.INE')
        >>> print(futures_code)  # Output: 'sc2403.INE'
    """
    Exchange_dict = {
        "SHFE": "SF",    # Shanghai Futures Exchange
        "CZCE": "ZF",    # Zhengzhou Commodity Exchange
        "DCE": "DF",     # Dalian Commodity Exchange
        "INE": "INE",    # Shanghai International Energy Exchange
        "GFEX": "GF"     # Guangzhou Futures Exchange
    }
    
    # Extract exchange suffix
    exchange_suffix = option_code.split(".")[-1]
    
    # Check if exchange is supported
    if exchange_suffix not in [v for k, v in Exchange_dict.items()]:
        raise KeyError(f"Exchange {exchange_suffix} is not supported by this function")
    
    # Get option detail data
    info = xtdata.get_option_detail_data(option_code)
    
    # Construct underlying futures code
    underline_code = info["OptUndlCode"] + "." + Exchange_dict[info["OptUndlMarket"]]
    
    return underline_code


def get_futures_from_index(index_code: str) -> List[str]:
    """
    Get futures contract codes from index code
    
    Returns current futures contracts corresponding to the given index.
    
    Args:
        index_code: Index code (e.g., '000300.SH' for CSI 300, '000905.SH' for CSI 500)
        
    Returns:
        List[str]: List of corresponding futures contract codes
        
    Example:
        >>> futures_list = get_futures_from_index("000905.SH")
        >>> print(futures_list)  # Output: ['IC2402.IF', 'IC2403.IF', 'IC2406.IF', 'IC2409.IF']
    """
    # Get all financial futures from CFFEX (China Financial Futures Exchange)
    financial_futures = xtdata.get_stock_list_in_sector("中金所")
    
    # Pattern to match futures contract codes
    # Format: 1-2 letters + 3-4 digits + .XX
    pattern = r'^[a-zA-Z]{1,2}\d{3,4}\.[A-Z]{2}$'
    
    # Filter to get only futures contracts
    future_list = []
    for code in financial_futures:
        if re.match(pattern, code):
            future_list.append(code)
    
    # Find futures contracts that match the index
    matching_futures = []
    for futures_code in future_list:
        try:
            # Get instrument detail
            info = xtdata._get_instrument_detail(futures_code)
            
            # Construct underlying index code
            underlying_index = (info["ExtendInfo"]['OptUndlCode'] + "." + 
                              info["ExtendInfo"]['OptUndlMarket'])
            
            # Check if it matches our target index
            if underlying_index == index_code:
                matching_futures.append(futures_code)
                
        except Exception as e:
            # Skip if unable to get detail for this contract
            continue
    
    return matching_futures


def get_option_underlying_info(option_code: str) -> dict:
    """
    Get detailed underlying information for an option
    
    Args:
        option_code: Option code
        
    Returns:
        dict: Underlying instrument information
        
    Example:
        >>> info = get_option_underlying_info('sc2403C465.INE')
        >>> print(info)
    """
    try:
        detail = xtdata.get_option_detail_data(option_code)
        return {
            'option_code': option_code,
            'underlying_code': detail.get('OptUndlCode', ''),
            'underlying_market': detail.get('OptUndlMarket', ''),
            'strike_price': detail.get('StrikePrice', 0),
            'option_type': detail.get('CallOrPut', ''),  # 'C' for Call, 'P' for Put
            'expiry_date': detail.get('ExpireDate', '')
        }
    except Exception as e:
        print(f'Error getting option underlying info: {e}')
        return {}


def get_stock_list_in_sector(sector_name: str) -> List[str]:
    """
    Get list of stocks in a sector
    
    Args:
        sector_name: Sector name (e.g., '沪深A股', '中金所')
        
    Returns:
        List[str]: List of stock codes in the sector
        
    Example:
        >>> stocks = get_stock_list_in_sector('沪深A股')
        >>> print(f"Total stocks: {len(stocks)}")
    """
    try:
        return xtdata.get_stock_list_in_sector(sector_name)
    except Exception as e:
        print(f'Error getting stock list in sector: {e}')
        return []
