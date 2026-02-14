"""Order Management Module - Cancel and query orders"""
from typing import List
from xtquant.xttrader import XtQuantTrader
from xtquant.xttype import StockAccount


def cancel_order(trader: XtQuantTrader, account: StockAccount, order_id: int) -> bool:
    """Cancel order by order ID"""
    try:
        result = trader.cancel_order_stock(account, order_id)
        return result == 0
    except Exception as e:
        print(f'Error canceling order: {e}')
        return False


def cancel_order_async(trader: XtQuantTrader, account: StockAccount, order_id: int) -> int:
    """Cancel order asynchronously"""
    return trader.cancel_order_stock_async(account, order_id)


def cancel_order_by_sysid(trader: XtQuantTrader, account: StockAccount, 
                          market: int, order_sysid: str) -> int:
    """Cancel order by system ID"""
    return trader.cancel_order_stock_sysid_async(account, market, order_sysid)


def query_orders(trader: XtQuantTrader, account: StockAccount) -> List:
    """Query all orders"""
    try:
        return trader.query_stock_orders(account)
    except Exception as e:
        print(f'Error querying orders: {e}')
        return []
