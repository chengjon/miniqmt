# coding:utf-8
"""
示例 9: 根据指数代码返回对应的期货合约

传入指数代码，返回对应的期货合约列表（当前）。

适用范围:
- 股指期货（如沪深300、中证500等）

原始文档: https://dict.thinktrader.net/nativeApi/code_examples.html
"""

from xtquant import xtdata
import re

def get_financial_futures_code_from_index(index_code: str) -> list:
    """
    传入指数代码，返回对应的期货合约（当前）
    
    Args:
        index_code: 指数代码，如"000300.SH","000905.SH"
    
    Returns:
        list: 对应期货合约列表
    """
    financial_futures = xtdata.get_stock_list_in_sector("中金所")
    future_list = []
    pattern = r'^[a-zA-Z]{1,2}\d{3,4}\.[A-Z]{2}$'
    
    for i in financial_futures:
        if re.match(pattern, i):
            future_list.append(i)
    
    ls = []
    for i in future_list:
        _info = xtdata._get_instrument_detail(i)
        _index_code = _info["ExtendInfo"]['OptUndlCode'] + "." + _info["ExtendInfo"]['OptUndlMarket']
        if _index_code == index_code:
            ls.append(i)
    
    return ls

if __name__ == "__main__":
    # 获取中证500指数对应的期货合约
    ls = get_financial_futures_code_from_index("000905.SH")
    print(f"指数代码: 000905.SH (中证500)")
    print(f"对应期货合约列表: {ls}")
    
    # 输出示例:
    # 指数代码: 000905.SH (中证500)
    # 对应期货合约列表: ['IC2402.IF', 'IC2403.IF', 'IC2406.IF', 'IC2409.IF']
