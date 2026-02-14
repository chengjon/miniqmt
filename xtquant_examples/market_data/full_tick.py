"""
Full Tick Module

This module provides functions for retrieving and parsing full tick (snapshot) data,
which includes comprehensive market information like bid/ask prices, volumes, and more.
"""

from typing import List, Dict, Optional
from xtquant import xtdata


def get_full_tick_data(stock_codes: List[str]) -> Dict[str, Dict]:
    """
    Get full tick data (market snapshot) for stocks
    
    Full tick data includes:
    - lastPrice: Latest price
    - open, high, low, lastClose: OHLC data
    - volume, amount: Trading volume and amount
    - bidPrice, bidVol: 5-level bid prices and volumes
    - askPrice, askVol: 5-level ask prices and volumes
    - And more...
    
    Args:
        stock_codes: List of stock codes
        
    Returns:
        Dict: Dictionary with stock codes as keys and tick data as values
        
    Example:
        >>> tick_data = get_full_tick_data(['000001.SZ', '600000.SH'])
        >>> for code, data in tick_data.items():
        ...     print(f"{code}: Last Price = {data['lastPrice']}")
    """
    try:
        return xtdata.get_full_tick(stock_codes)
    except Exception as e:
        print(f'Error getting full tick data: {e}')
        return {}


def parse_tick_data(tick_data: Dict) -> Dict:
    """
    Parse and extract key information from tick data
    
    Args:
        tick_data: Raw tick data dictionary for a single stock
        
    Returns:
        Dict: Parsed tick data with key fields
        
    Example:
        >>> tick = get_full_tick_data(['000001.SZ'])
        >>> parsed = parse_tick_data(tick['000001.SZ'])
        >>> print(f"Price: {parsed['price']}, Volume: {parsed['volume']}")
    """
    try:
        parsed = {
            'price': tick_data.get('lastPrice', 0),
            'open': tick_data.get('open', 0),
            'high': tick_data.get('high', 0),
            'low': tick_data.get('low', 0),
            'pre_close': tick_data.get('lastClose', 0),
            'volume': tick_data.get('volume', 0),
            'amount': tick_data.get('amount', 0),
            'bid_prices': tick_data.get('bidPrice', [0] * 5),
            'bid_volumes': tick_data.get('bidVol', [0] * 5),
            'ask_prices': tick_data.get('askPrice', [0] * 5),
            'ask_volumes': tick_data.get('askVol', [0] * 5),
            'time': tick_data.get('time', ''),
        }
        
        # Calculate change
        if parsed['pre_close'] > 0:
            parsed['change'] = parsed['price'] - parsed['pre_close']
            parsed['change_pct'] = (parsed['change'] / parsed['pre_close']) * 100
        else:
            parsed['change'] = 0
            parsed['change_pct'] = 0
        
        return parsed
        
    except Exception as e:
        print(f'Error parsing tick data: {e}')
        return {}


def get_bid_ask_spread(stock_code: str) -> Optional[float]:
    """
    Get bid-ask spread for a stock
    
    Args:
        stock_code: Stock code
        
    Returns:
        float: Bid-ask spread (ask price - bid price), or None if unavailable
        
    Example:
        >>> spread = get_bid_ask_spread('000001.SZ')
        >>> print(f"Spread: {spread}")
    """
    try:
        tick = xtdata.get_full_tick([stock_code])
        if stock_code not in tick:
            return None
        
        tick_data = tick[stock_code]
        bid_price = tick_data.get('bidPrice', [0])[0]
        ask_price = tick_data.get('askPrice', [0])[0]
        
        if bid_price > 0 and ask_price > 0:
            return ask_price - bid_price
        return None
        
    except Exception as e:
        print(f'Error getting bid-ask spread: {e}')
        return None


def get_market_depth(stock_code: str, levels: int = 5) -> Dict:
    """
    Get market depth (order book) for a stock
    
    Args:
        stock_code: Stock code
        levels: Number of price levels (1-5)
        
    Returns:
        Dict: Market depth with bid and ask sides
        
    Example:
        >>> depth = get_market_depth('000001.SZ', levels=5)
        >>> print("Bid side:", depth['bids'])
        >>> print("Ask side:", depth['asks'])
    """
    try:
        tick = xtdata.get_full_tick([stock_code])
        if stock_code not in tick:
            return {'bids': [], 'asks': []}
        
        tick_data = tick[stock_code]
        
        bid_prices = tick_data.get('bidPrice', [0] * 5)[:levels]
        bid_volumes = tick_data.get('bidVol', [0] * 5)[:levels]
        ask_prices = tick_data.get('askPrice', [0] * 5)[:levels]
        ask_volumes = tick_data.get('askVol', [0] * 5)[:levels]
        
        bids = [
            {'price': price, 'volume': volume}
            for price, volume in zip(bid_prices, bid_volumes)
            if price > 0
        ]
        
        asks = [
            {'price': price, 'volume': volume}
            for price, volume in zip(ask_prices, ask_volumes)
            if price > 0
        ]
        
        return {
            'stock_code': stock_code,
            'bids': bids,
            'asks': asks,
            'bid_total_volume': sum(bid_volumes),
            'ask_total_volume': sum(ask_volumes)
        }
        
    except Exception as e:
        print(f'Error getting market depth: {e}')
        return {'bids': [], 'asks': []}


def get_price_limits(stock_code: str) -> Dict:
    """
    Get price limits (upper and lower limits) for a stock
    
    Args:
        stock_code: Stock code
        
    Returns:
        Dict: Price limits information
        
    Example:
        >>> limits = get_price_limits('000001.SZ')
        >>> print(f"Upper limit: {limits['upper']}, Lower limit: {limits['lower']}")
    """
    try:
        tick = xtdata.get_full_tick([stock_code])
        if stock_code not in tick:
            return {}
        
        tick_data = tick[stock_code]
        
        return {
            'stock_code': stock_code,
            'upper_limit': tick_data.get('upperLimit', 0),
            'lower_limit': tick_data.get('lowerLimit', 0),
            'current_price': tick_data.get('lastPrice', 0)
        }
        
    except Exception as e:
        print(f'Error getting price limits: {e}')
        return {}


def is_at_limit(stock_code: str, limit_type: str = 'upper') -> bool:
    """
    Check if stock is at price limit
    
    Args:
        stock_code: Stock code
        limit_type: 'upper' for upper limit, 'lower' for lower limit
        
    Returns:
        bool: True if at specified limit
        
    Example:
        >>> if is_at_limit('000001.SZ', 'upper'):
        ...     print("Stock hit upper limit!")
    """
    try:
        limits = get_price_limits(stock_code)
        if not limits:
            return False
        
        current = limits['current_price']
        
        if limit_type == 'upper':
            limit = limits['upper_limit']
        else:
            limit = limits['lower_limit']
        
        # Allow small tolerance for floating point comparison
        return abs(current - limit) < 0.01 if limit > 0 else False
        
    except Exception as e:
        print(f'Error checking limit status: {e}')
        return False


def get_tick_summary(stock_codes: List[str]) -> List[Dict]:
    """
    Get summary information for multiple stocks
    
    Args:
        stock_codes: List of stock codes
        
    Returns:
        List[Dict]: List of summary dictionaries
        
    Example:
        >>> summaries = get_tick_summary(['000001.SZ', '600000.SH'])
        >>> for summary in summaries:
        ...     print(f"{summary['code']}: {summary['price']} ({summary['change_pct']:.2f}%)")
    """
    try:
        tick_data = xtdata.get_full_tick(stock_codes)
        summaries = []
        
        for code in stock_codes:
            if code not in tick_data:
                continue
            
            data = tick_data[code]
            parsed = parse_tick_data(data)
            
            summary = {
                'code': code,
                'price': parsed['price'],
                'change': parsed['change'],
                'change_pct': parsed['change_pct'],
                'volume': parsed['volume'],
                'amount': parsed['amount'],
                'high': parsed['high'],
                'low': parsed['low'],
                'time': parsed['time']
            }
            
            summaries.append(summary)
        
        return summaries
        
    except Exception as e:
        print(f'Error getting tick summary: {e}')
        return []
