"""Position Query Module - Query positions and assets"""
from typing import Dict, Tuple
from xtquant.xttrader import XtQuantTrader
from xtquant.xttype import StockAccount


def query_stock_asset(trader: XtQuantTrader, account: StockAccount) -> Dict:
    """Query account assets"""
    try:
        asset = trader.query_stock_asset(account)
        return {
            'cash': asset.m_dCash,
            'available_cash': asset.m_dAvailable,
            'total_asset': asset.m_dBalance,
            'market_value': asset.m_dMarketValue
        }
    except Exception as e:
        print(f'Error querying asset: {e}')
        return {}


def query_stock_positions(trader: XtQuantTrader, account: StockAccount) -> Dict[str, Dict]:
    """Query stock positions"""
    try:
        positions = trader.query_stock_positions(account)
        return {
            pos.stock_code: {
                'total_volume': pos.m_nVolume,
                'available_volume': pos.m_nCanUseVolume,
                'cost_price': pos.m_dOpenPrice,
                'market_value': pos.m_dMarketValue
            }
            for pos in positions
        }
    except Exception as e:
        print(f'Error querying positions: {e}')
        return {}


def get_available_cash(trader: XtQuantTrader, account: StockAccount) -> float:
    """Get available cash"""
    asset_info = query_stock_asset(trader, account)
    return asset_info.get('available_cash', 0.0)


def get_position_volume(trader: XtQuantTrader, account: StockAccount, 
                       stock_code: str) -> Tuple[int, int]:
    """Get position volume (total, available)"""
    positions = query_stock_positions(trader, account)
    if stock_code in positions:
        pos = positions[stock_code]
        return pos['total_volume'], pos['available_volume']
    return 0, 0
