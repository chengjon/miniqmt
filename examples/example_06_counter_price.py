# coding:utf-8
"""
示例 6: 获取对手价

以卖出为例，展示如何获取对手价（买一价），若买一价为0则取最新价。

说明:
- 卖出时对手价为买一价
- 买入时对手价为卖一价
- 若对手价为0（涨跌停），则取最新价

原始文档: https://dict.thinktrader.net/nativeApi/code_examples.html
"""

import pandas as pd
import numpy as np
from xtquant import xtdata

# 以卖出为例
to_do_trade_list = ["000001.SZ"]
tick = xtdata.get_full_tick(to_do_trade_list)

# 取买一价为对手价，若买一价为0，说明已经跌停，则取最新价
for i in tick:
    fix_price = tick[i]["bidPrice"][0] if tick[i]["bidPrice"][0] != 0 else tick[i]["lastPrice"]
    print(f"股票代码: {i}")
    print(f"对手价(卖出): {fix_price}")
    print(f"买一价: {tick[i]['bidPrice'][0]}")
    print(f"最新价: {tick[i]['lastPrice']}")
    print("-" * 40)

# 输出示例:
# 股票代码: 000001.SZ
# 对手价(卖出): 10.01
# 买一价: 10.01
# 最新价: 10.02
