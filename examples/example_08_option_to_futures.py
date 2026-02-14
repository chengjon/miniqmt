# coding:utf-8
"""
示例 8: 根据商品期货期权代码获取对应的商品期货合约代码

根据商品期货期权代码获取对应的商品期货合约代码。

注意事项:
- 该函数不适用于股指期货期权与ETF期权
- 仅适用于商品期货期权

原始文档: https://dict.thinktrader.net/nativeApi/code_examples.html
"""

from xtquant import xtdata

def get_option_underline_code(code: str) -> str:
    """
    根据商品期权代码获取对应的具体商品期货合约
    
    注意：该函数不适用于股指期货期权与ETF期权
    
    Args:
        code: str 期权代码
    
    Returns:
        对应的期货合约代码，如果查询失败返回None
    
    Raises:
        KeyError: 如果交易所不支持
    """
    Exchange_dict = {
        "SHFE": "SF",
        "CZCE": "ZF",
        "DCE": "DF",
        "INE": "INE",
        "GFEX": "GF"
    }
    
    if code.split(".")[-1] not in [v for k, v in Exchange_dict.items()]:
        raise KeyError("此函数不支持该交易所合约")
    
    info = xtdata.get_option_detail_data(code)
    
    # 检查返回的数据是否有效
    if info is None:
        print(f"警告: 无法获取期权 {code} 的详细信息")
        print("可能原因:")
        print("  1. 期权合约代码已过期")
        print("  2. 期权数据未下载")
        print("  3. 合约代码格式错误")
        return None
    
    if "OptUndlCode" not in info or "OptUndlMarket" not in info:
        print(f"警告: 期权 {code} 的数据不完整")
        return None
    
    underline_code = info["OptUndlCode"] + "." + Exchange_dict[info["OptUndlMarket"]]
    
    return underline_code

if __name__ == "__main__":
    print("=" * 60)
    print("商品期货期权到期货合约映射示例")
    print("=" * 60)
    
    # 测试多个期权代码（从旧到新）
    test_codes = [
        'sc2403C465.INE',  # 原始示例（可能已过期）
        'sc2505C500.INE',  # 2025年5月到期
        'cu2505C70000.SF', # 铜期权
    ]
    
    for option_code in test_codes:
        print(f"\n期权代码: {option_code}")
        try:
            futures_code = get_option_underline_code(option_code)
            if futures_code:
                print(f"✅ 对应期货合约: {futures_code}")
            else:
                print(f"❌ 无法获取对应的期货合约")
        except KeyError as e:
            print(f"❌ 错误: {e}")
        except Exception as e:
            print(f"❌ 未知错误: {e}")
    
    print("\n" + "=" * 60)
    print("说明:")
    print("- 期权代码格式: 标的代码+到期月份+C/P+行权价+交易所")
    print("- C表示看涨期权，P表示看跌期权")
    print("- 如果所有测试都失败，可能需要先下载期权数据")
    print("=" * 60)
