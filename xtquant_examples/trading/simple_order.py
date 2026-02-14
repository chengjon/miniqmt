"""
Simple Order Module

WARNING: This module performs real trading operations. Use with extreme caution.

Provides basic order placement functions with parameter validation.
"""

from xtquant.xttrader import XtQuantTrader
from xtquant.xttype import StockAccount
from ..utils.validators import validate_stock_code, validate_volume, validate_price


def place_order(trader: XtQuantTrader, account: StockAccount, stock_code: str,
                order_type: int, volume: int, price_type: int, price: float,
                strategy_name: str = '', order_remark: str = '') -> int:
    """
    Place order (synchronous)
    
    WARNING: This function places real orders. Ensure parameters are correct.
    
    Args:
        trader: XtQuantTrader instance
        account: StockAccount instance
        stock_code: Stock code
        order_type: Order type (e.g., xtconstant.STOCK_BUY, xtconstant.STOCK_SELL)
        volume: Order volume (must be multiple of 100 for stocks)
        price_type: Price type (e.g., xtconstant.FIX_PRICE, xtconstant.LATEST_PRICE)
        price: Order price
        strategy_name: Strategy name
        order_remark: Order remark
        
    Returns:
        int: Order ID
    """
    # Validate parameters
    if not validate_stock_code(stock_code):
        raise ValueError(f"Invalid stock code: {stock_code}")
    if not validate_volume(volume):
        raise ValueError(f"Invalid volume: {volume}")
    if not validate_price(price):
        raise ValueError(f"Invalid price: {price}")
    
    return trader.order_stock(account, stock_code, order_type, volume, 
                             price_type, price, strategy_name, order_remark)


def place_order_async(trader: XtQuantTrader, account: StockAccount, stock_code: str,
                     order_type: int, volume: int, price_type: int, price: float,
                     strategy_name: str = '', order_remark: str = '') -> int:
    """Place order (asynchronous)"""
    if not validate_stock_code(stock_code):
        raise ValueError(f"Invalid stock code: {stock_code}")
    if not validate_volume(volume):
        raise ValueError(f"Invalid volume: {volume}")
    if not validate_price(price):
        raise ValueError(f"Invalid price: {price}")
    
    return trader.order_stock_async(account, stock_code, order_type, volume,
                                   price_type, price, strategy_name, order_remark)
