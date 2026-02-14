"""
Realtime Subscription Module

This module provides functions for subscribing to real-time market data,
including individual stock quotes and whole market quotes.
"""

from typing import Optional, Callable, List
from xtquant import xtdata


def subscribe_quote(
    stock_code: str,
    period: str = '1d',
    count: int = -1,
    callback: Optional[Callable] = None
) -> bool:
    """
    Subscribe to real-time quote for a stock
    
    After subscription, you can get real-time data through get_market_data functions,
    or receive updates through the callback function.
    
    Args:
        stock_code: Stock code (e.g., '000001.SZ')
        period: Data period ('tick', '1m', '5m', '15m', '30m', '1h', '1d')
        count: Number of historical bars to include (-1 for all available)
        callback: Callback function to receive real-time updates
        
    Returns:
        bool: True if subscription successful
        
    Example:
        >>> # Subscribe without callback
        >>> subscribe_quote('000001.SZ', period='1d', count=-1)
        True
        
        >>> # Subscribe with callback
        >>> def on_data(data):
        ...     print(f"Received data: {data}")
        >>> subscribe_quote('000001.SZ', period='1m', callback=on_data)
        True
    
    Note:
        - Callback function receives data parameter containing the updated quote
        - Use count=-1 to get all intraday data
        - Must call run() to keep the subscription active
    """
    try:
        print(f'Subscribing to {stock_code}, period: {period}')
        
        xtdata.subscribe_quote(
            stock_code=stock_code,
            period=period,
            count=count,
            callback=callback
        )
        
        print(f'Successfully subscribed to {stock_code}')
        return True
        
    except Exception as e:
        print(f'Error subscribing to {stock_code}: {e}')
        return False


def subscribe_quote_batch(
    stock_codes: List[str],
    period: str = '1d',
    count: int = -1,
    callback: Optional[Callable] = None
) -> dict:
    """
    Subscribe to real-time quotes for multiple stocks
    
    Args:
        stock_codes: List of stock codes
        period: Data period
        count: Number of historical bars
        callback: Callback function (receives data for all subscribed stocks)
        
    Returns:
        dict: Subscription results for each stock
        
    Example:
        >>> codes = ['000001.SZ', '600000.SH']
        >>> def on_data(data):
        ...     for code, quote in data.items():
        ...         print(f"{code}: {quote}")
        >>> subscribe_quote_batch(codes, period='1d', callback=on_data)
    """
    results = {}
    
    for stock_code in stock_codes:
        success = subscribe_quote(
            stock_code=stock_code,
            period=period,
            count=count,
            callback=callback
        )
        results[stock_code] = success
    
    success_count = sum(results.values())
    print(f'Subscribed to {success_count}/{len(stock_codes)} stocks successfully')
    
    return results


def subscribe_whole_quote(
    markets: List[str],
    callback: Callable
) -> bool:
    """
    Subscribe to whole market real-time quotes
    
    This function subscribes to all stocks in specified markets, receiving
    real-time tick updates for the entire market.
    
    Args:
        markets: List of market codes (e.g., ['SH', 'SZ', 'BJ'])
        callback: Callback function to receive market-wide updates
        
    Returns:
        bool: True if subscription successful
        
    Example:
        >>> def on_market_data(data):
        ...     for code, tick in data.items():
        ...         price = tick[0]['lastPrice']
        ...         print(f"{code}: {price}")
        >>> subscribe_whole_quote(['SH', 'SZ'], callback=on_market_data)
        True
    
    Warning:
        - Whole market subscription generates high data volume
        - Ensure your callback function is efficient
        - Consider filtering stocks in the callback to reduce processing load
    """
    try:
        print(f'Subscribing to whole market: {markets}')
        
        xtdata.subscribe_whole_quote(
            code_list=markets,
            callback=callback
        )
        
        print(f'Successfully subscribed to markets: {markets}')
        return True
        
    except Exception as e:
        print(f'Error subscribing to whole market: {e}')
        return False


def unsubscribe_quote(stock_code: str, period: str = '1d') -> bool:
    """
    Unsubscribe from real-time quote
    
    Args:
        stock_code: Stock code
        period: Data period
        
    Returns:
        bool: True if unsubscription successful
        
    Example:
        >>> unsubscribe_quote('000001.SZ', period='1d')
        True
    
    Note:
        XtQuant API manages subscriptions automatically.
        Explicit unsubscription is usually not necessary.
    """
    try:
        print(f'Unsubscribing from {stock_code}, period: {period}')
        
        xtdata.unsubscribe_quote(
            stock_code=stock_code,
            period=period
        )
        
        print(f'Successfully unsubscribed from {stock_code}')
        return True
        
    except Exception as e:
        print(f'Error unsubscribing from {stock_code}: {e}')
        return False


def run() -> None:
    """
    Block main thread to keep subscriptions active
    
    This function must be called after setting up subscriptions with callbacks.
    It blocks the main thread, allowing the subscription callbacks to continue
    receiving data.
    
    Example:
        >>> # Set up subscriptions
        >>> subscribe_quote('000001.SZ', callback=my_callback)
        >>> subscribe_quote('600000.SH', callback=my_callback)
        >>> 
        >>> # Block main thread
        >>> run()  # Program will run until interrupted
    
    Note:
        - This function blocks indefinitely
        - Use Ctrl+C to stop the program
        - Without this call, the program will exit and subscriptions will stop
    """
    print('Starting subscription loop (Press Ctrl+C to stop)...')
    try:
        xtdata.run()
    except KeyboardInterrupt:
        print('\nSubscription stopped by user')


def create_callback_wrapper(
    on_update: Callable,
    filter_func: Optional[Callable] = None
) -> Callable:
    """
    Create a callback wrapper with optional filtering
    
    Args:
        on_update: Function to call with filtered data
        filter_func: Optional function to filter data (returns True to include)
        
    Returns:
        Callable: Wrapped callback function
        
    Example:
        >>> def my_handler(data):
        ...     print(f"Filtered data: {data}")
        >>> 
        >>> def my_filter(code, quote):
        ...     # Only process stocks with price > 10
        ...     return quote[0]['lastPrice'] > 10
        >>> 
        >>> callback = create_callback_wrapper(my_handler, my_filter)
        >>> subscribe_quote('000001.SZ', callback=callback)
    """
    def wrapper(data: dict):
        if filter_func:
            filtered_data = {
                code: quote
                for code, quote in data.items()
                if filter_func(code, quote)
            }
            if filtered_data:
                on_update(filtered_data)
        else:
            on_update(data)
    
    return wrapper


def get_subscription_status() -> dict:
    """
    Get current subscription status
    
    Returns:
        dict: Information about active subscriptions
        
    Example:
        >>> status = get_subscription_status()
        >>> print(f"Active subscriptions: {status}")
    
    Note:
        XtQuant API doesn't provide direct subscription status query.
        This is a placeholder for future implementation.
    """
    print('Note: XtQuant API does not provide subscription status query')
    return {
        'note': 'Subscription status not available through API',
        'recommendation': 'Track subscriptions in your application code'
    }

