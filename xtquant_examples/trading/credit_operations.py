"""Credit Operations Module - Credit account operations"""
from xtquant.xttrader import XtQuantTrader
from xtquant.xttype import StockAccount
from xtquant import xtconstant


def repay_cash(trader: XtQuantTrader, account: StockAccount, amount: float) -> int:
    """
    Repay cash for credit account
    
    Args:
        trader: XtQuantTrader instance
        account: Credit account (account_type='CREDIT')
        amount: Repayment amount
        
    Returns:
        int: Order ID
    """
    # Use a placeholder stock code for repayment operation
    stock_code = '600000.SH'
    volume = 200  # Placeholder volume
    
    return trader.order_stock(
        account, stock_code,
        xtconstant.CREDIT_DIRECT_CASH_REPAY,
        amount,  # Amount as volume parameter
        xtconstant.FIX_PRICE,
        -1,  # Price not used for repayment
        'credit_repay',
        f'Repay {amount}'
    )
