"""
Counter Price Module

This module provides functions for calculating counter prices for trading.
Counter price is the best available price on the opposite side of the order book.
"""

from typing import Dict, Optional
from xtquant import xtdata


def get_counter_price(stock_code: str, direction: str = 'sell') -> float:
    """
    Get counter price for trading
    
    Counter price logic:
    - For selling: Use bid price (买一价) as counter price
      If bid price is 0 (limit down), use last price
    - For buying: Use ask price (卖一价) as counter price
      If ask price is 0 (limit up), use last price
    
    Args:
        stock_code: Stock code (e.g., '000001.SZ')
        direction: Trading direction ('sell' or 'buy')
        
    Returns:
        float: Counter price, or 0 if unavailable
        
    Example:
        >>> # Get counter price for selling
        >>> sell_price = get_counter_price('000001.SZ', 'sell')
        >>> print(f"Sell at: {sell_price}")
        
        >>> # Get counter price for buying
        >>> buy_price = get_counter_price('000001.SZ', 'buy')
        >>> print(f"Buy at: {buy_price}")
    
    Note:
        - Counter price ensures immediate execution by matching existing orders
        - Returns last price when limit is reached (no counter orders available)
    """
    try:
        tick = xtdata.get_full_tick([stock_code])
        if stock_code not in tick:
            print(f'No tick data available for {stock_code}')
            return 0.0
        
        tick_data = tick[stock_code]
        last_price = tick_data.get('lastPrice', 0)
        
        if direction.lower() == 'sell':
            # For selling, use bid price (买一价)
            bid_price = tick_data.get('bidPrice', [0])[0]
            # If bid price is 0, stock may be at limit down, use last price
            return bid_price if bid_price != 0 else last_price
        else:
            # For buying, use ask price (卖一价)
            ask_price = tick_data.get('askPrice', [0])[0]
            # If ask price is 0, stock may be at limit up, use last price
            return ask_price if ask_price != 0 else last_price
            
    except Exception as e:
        print(f'Error getting counter price for {stock_code}: {e}')
        return 0.0


def get_counter_price_with_level(
    stock_code: str,
    direction: str = 'sell',
    level: int = 1
) -> float:
    """
    Get counter price at specified level
    
    Args:
        stock_code: Stock code
        direction: Trading direction ('sell' or 'buy')
        level: Price level (1-5, where 1 is best price)
        
    Returns:
        float: Counter price at specified level
        
    Example:
        >>> # Get second best bid price for selling
        >>> price = get_counter_price_with_level('000001.SZ', 'sell', level=2)
    """
    try:
        if level < 1 or level > 5:
            print(f'Invalid level: {level}. Must be between 1 and 5')
            return 0.0
        
        tick = xtdata.get_full_tick([stock_code])
        if stock_code not in tick:
            return 0.0
        
        tick_data = tick[stock_code]
        last_price = tick_data.get('lastPrice', 0)
        
        if direction.lower() == 'sell':
            bid_prices = tick_data.get('bidPrice', [0] * 5)
            price = bid_prices[level - 1] if len(bid_prices) >= level else 0
            return price if price != 0 else last_price
        else:
            ask_prices = tick_data.get('askPrice', [0] * 5)
            price = ask_prices[level - 1] if len(ask_prices) >= level else 0
            return price if price != 0 else last_price
            
    except Exception as e:
        print(f'Error getting counter price with level: {e}')
        return 0.0


def get_counter_price_batch(
    stock_codes: list,
    direction: str = 'sell'
) -> Dict[str, float]:
    """
    Get counter prices for multiple stocks
    
    Args:
        stock_codes: List of stock codes
        direction: Trading direction
        
    Returns:
        Dict: Dictionary mapping stock codes to counter prices
        
    Example:
        >>> codes = ['000001.SZ', '600000.SH', '000002.SZ']
        >>> prices = get_counter_price_batch(codes, 'sell')
        >>> for code, price in prices.items():
        ...     print(f"{code}: {price}")
    """
    try:
        tick_data = xtdata.get_full_tick(stock_codes)
        prices = {}
        
        for stock_code in stock_codes:
            if stock_code not in tick_data:
                prices[stock_code] = 0.0
                continue
            
            tick = tick_data[stock_code]
            last_price = tick.get('lastPrice', 0)
            
            if direction.lower() == 'sell':
                bid_price = tick.get('bidPrice', [0])[0]
                prices[stock_code] = bid_price if bid_price != 0 else last_price
            else:
                ask_price = tick.get('askPrice', [0])[0]
                prices[stock_code] = ask_price if ask_price != 0 else last_price
        
        return prices
        
    except Exception as e:
        print(f'Error getting counter prices batch: {e}')
        return {}


def get_best_execution_price(
    stock_code: str,
    direction: str,
    volume: int
) -> Optional[float]:
    """
    Get best execution price considering order volume
    
    This function calculates the average execution price when placing
    an order that may consume multiple price levels.
    
    Args:
        stock_code: Stock code
        direction: Trading direction ('sell' or 'buy')
        volume: Order volume (in shares)
        
    Returns:
        float: Estimated average execution price, or None if insufficient liquidity
        
    Example:
        >>> # Estimate price for selling 10000 shares
        >>> price = get_best_execution_price('000001.SZ', 'sell', 10000)
        >>> if price:
        ...     print(f"Estimated execution price: {price}")
    """
    try:
        tick = xtdata.get_full_tick([stock_code])
        if stock_code not in tick:
            return None
        
        tick_data = tick[stock_code]
        
        if direction.lower() == 'sell':
            prices = tick_data.get('bidPrice', [0] * 5)
            volumes = tick_data.get('bidVol', [0] * 5)
        else:
            prices = tick_data.get('askPrice', [0] * 5)
            volumes = tick_data.get('askVol', [0] * 5)
        
        # Calculate weighted average price
        remaining_volume = volume
        total_cost = 0.0
        
        for price, available_vol in zip(prices, volumes):
            if price == 0 or available_vol == 0:
                continue
            
            if remaining_volume <= available_vol:
                total_cost += remaining_volume * price
                remaining_volume = 0
                break
            else:
                total_cost += available_vol * price
                remaining_volume -= available_vol
        
        if remaining_volume > 0:
            # Not enough liquidity
            print(f'Warning: Insufficient liquidity. {remaining_volume} shares cannot be filled')
            return None
        
        return total_cost / volume
        
    except Exception as e:
        print(f'Error calculating best execution price: {e}')
        return None


def get_price_impact(
    stock_code: str,
    direction: str,
    volume: int
) -> Optional[float]:
    """
    Estimate price impact of an order
    
    Args:
        stock_code: Stock code
        direction: Trading direction
        volume: Order volume
        
    Returns:
        float: Estimated price impact as percentage, or None if unavailable
        
    Example:
        >>> impact = get_price_impact('000001.SZ', 'sell', 10000)
        >>> if impact:
        ...     print(f"Estimated price impact: {impact:.2f}%")
    """
    try:
        tick = xtdata.get_full_tick([stock_code])
        if stock_code not in tick:
            return None
        
        tick_data = tick[stock_code]
        last_price = tick_data.get('lastPrice', 0)
        
        if last_price == 0:
            return None
        
        execution_price = get_best_execution_price(stock_code, direction, volume)
        
        if execution_price is None:
            return None
        
        # Calculate impact as percentage difference from last price
        impact = ((execution_price - last_price) / last_price) * 100
        
        # For selling, negative impact means worse price
        # For buying, positive impact means worse price
        if direction.lower() == 'sell':
            return -impact  # Make it positive for worse price
        else:
            return impact
            
    except Exception as e:
        print(f'Error calculating price impact: {e}')
        return None

