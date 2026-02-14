"""
Dividend Adjustment Module

This module provides functions for calculating dividend-adjusted prices
(forward adjustment, backward adjustment, and ratio adjustments).
"""

import pandas as pd
import numpy as np
from xtquant import xtdata


def calculate_forward_adjustment(
    quote_data: pd.DataFrame,
    dividend_data: pd.DataFrame
) -> pd.DataFrame:
    """
    Calculate forward dividend adjustment (前复权)
    
    Forward adjustment adjusts historical prices to current price level.
    
    Args:
        quote_data: DataFrame with price data
        dividend_data: DataFrame with dividend information
        
    Returns:
        pd.DataFrame: Forward-adjusted price data
        
    Example:
        >>> prices = xtdata.get_market_data(['close'], ['002594.SZ'], '1d', dividend_type='none')['close'].T
        >>> dividends = xtdata.get_divid_factors('002594.SZ')
        >>> adjusted = calculate_forward_adjustment(prices, dividends)
    """
    quote_datas = quote_data.copy()
    
    def calc_front(v, d):
        return ((v - d['interest'] + d['allotPrice'] * d['allotNum'])
                / (1 + d['allotNum'] + d['stockBonus'] + d['stockGift']))
    
    for qi in range(len(quote_datas)):
        q = quote_datas.iloc[qi]
        for di in range(len(dividend_data)):
            d = dividend_data.iloc[di]
            if d.name <= q.name:
                continue
            q.iloc[0] = calc_front(q.iloc[0], d)
    
    return quote_datas


def calculate_backward_adjustment(
    quote_data: pd.DataFrame,
    dividend_data: pd.DataFrame
) -> pd.DataFrame:
    """
    Calculate backward dividend adjustment (后复权)
    
    Backward adjustment adjusts historical prices forward from their original values.
    
    Args:
        quote_data: DataFrame with price data
        dividend_data: DataFrame with dividend information
        
    Returns:
        pd.DataFrame: Backward-adjusted price data
    """
    quote_datas = quote_data.copy()
    
    def calc_back(v, d):
        return ((v * (1.0 + d['stockGift'] + d['stockBonus'] + d['allotNum'])
                + d['interest'] - d['allotNum'] * d['allotPrice']))
    
    for qi in range(len(quote_datas)):
        q = quote_datas.iloc[qi]
        for di in range(len(dividend_data) - 1, -1, -1):
            d = dividend_data.iloc[di]
            if d.name > q.name:
                continue
            q.iloc[0] = calc_back(q.iloc[0], d)
    
    return quote_datas


def calculate_forward_ratio(
    quote_data: pd.DataFrame,
    dividend_data: pd.DataFrame
) -> pd.DataFrame:
    """
    Calculate forward ratio adjustment (等比前复权)
    
    Args:
        quote_data: DataFrame with price data
        dividend_data: DataFrame with dividend information
        
    Returns:
        pd.DataFrame: Forward ratio-adjusted price data
    """
    drl = _gen_divid_ratio(quote_data, dividend_data)
    drlf = drl / drl.iloc[-1]
    result = (quote_data * drlf).apply(lambda x: round(x, 2))
    return result


def calculate_backward_ratio(
    quote_data: pd.DataFrame,
    dividend_data: pd.DataFrame
) -> pd.DataFrame:
    """
    Calculate backward ratio adjustment (等比后复权)
    
    Args:
        quote_data: DataFrame with price data
        dividend_data: DataFrame with dividend information
        
    Returns:
        pd.DataFrame: Backward ratio-adjusted price data
    """
    drl = _gen_divid_ratio(quote_data, dividend_data)
    result = (quote_data * drl).apply(lambda x: round(x, 2))
    return result


def _gen_divid_ratio(quote_datas: pd.DataFrame, divid_datas: pd.DataFrame) -> pd.DataFrame:
    """
    Generate dividend ratio series
    
    Internal helper function for ratio calculations.
    """
    drl = []
    dr = 1.0
    qi = 0
    qdl = len(quote_datas)
    di = 0
    ddl = len(divid_datas)
    
    while qi < qdl and di < ddl:
        qd = quote_datas.iloc[qi]
        dd = divid_datas.iloc[di]
        if qd.name >= dd.name:
            dr *= dd['dr']
            di += 1
        if qd.name <= dd.name:
            drl.append(dr)
            qi += 1
    
    while qi < qdl:
        drl.append(dr)
        qi += 1
    
    return pd.DataFrame(drl, index=quote_datas.index, columns=quote_datas.columns)


def get_divid_factors(stock_code: str) -> pd.DataFrame:
    """
    Get dividend factors for a stock
    
    Args:
        stock_code: Stock code
        
    Returns:
        pd.DataFrame: Dividend factors data
        
    Example:
        >>> factors = get_divid_factors('002594.SZ')
        >>> print(factors)
    """
    try:
        return xtdata.get_divid_factors(stock_code)
    except Exception as e:
        print(f'Error getting dividend factors: {e}')
        return pd.DataFrame()
