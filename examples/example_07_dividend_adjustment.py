# coding:utf-8
"""
示例 7: 复权计算方式

展示如何计算前复权、后复权、等比前复权、等比后复权。

复权类型说明:
- 前复权: 以当前价格为基准，调整历史价格
- 后复权: 以历史价格为基准，调整当前价格
- 等比前复权: 使用除权因子进行等比例前复权
- 等比后复权: 使用除权因子进行等比例后复权

原始文档: https://dict.thinktrader.net/nativeApi/code_examples.html
"""

import numpy as np
import pandas as pd
from xtquant import xtdata

def gen_divid_ratio(quote_datas, divid_datas):
    """生成除权因子序列"""
    drl = []
    dr = 1.0
    qi = 0
    qdl = len(quote_datas)
    di = 0
    ddl = len(divid_datas)
    
    while qi < qdl and di < ddl:
        qd = quote_datas.iloc[qi]
        dd = divid_datas.iloc[di]
        if qd.name >= dd.name:
            dr *= dd['dr']
            di += 1
        if qd.name <= dd.name:
            drl.append(dr)
            qi += 1
    
    while qi < qdl:
        drl.append(dr)
        qi += 1
    
    return pd.DataFrame(drl, index=quote_datas.index, columns=quote_datas.columns)

def process_forward_ratio(quote_datas, divid_datas):
    """等比前复权"""
    drl = gen_divid_ratio(quote_datas, divid_datas)
    drlf = drl / drl.iloc[-1]
    result = (quote_datas * drlf).apply(lambda x: round(x, 2))
    return result

def process_backward_ratio(quote_datas, divid_datas):
    """等比后复权"""
    drl = gen_divid_ratio(quote_datas, divid_datas)
    result = (quote_datas * drl).apply(lambda x: round(x, 2))
    return result

def process_forward(quote_datas1, divid_datas):
    """前复权"""
    quote_datas = quote_datas1.copy()
    
    def calc_front(v, d):
        return ((v - d['interest'] + d['allotPrice'] * d['allotNum'])
                / (1 + d['allotNum'] + d['stockBonus'] + d['stockGift']))
    
    for qi in range(len(quote_datas)):
        q = quote_datas.iloc[qi]
        for di in range(len(divid_datas)):
            d = divid_datas.iloc[di]
            if d.name <= q.name:
                continue
            q.iloc[0] = calc_front(q.iloc[0], d)
    
    return quote_datas

def process_backward(quote_datas1, divid_datas):
    """后复权"""
    quote_datas = quote_datas1.copy()
    
    def calc_back(v, d):
        return ((v * (1.0 + d['stockGift'] + d['stockBonus'] + d['allotNum'])
                + d['interest'] - d['allotNum'] * d['allotPrice']))
    
    for qi in range(len(quote_datas)):
        q = quote_datas.iloc[qi]
        for di in range(len(divid_datas) - 1, -1, -1):
            d = divid_datas.iloc[di]
            if d.name > q.name:
                continue
            q.iloc[0] = calc_back(q.iloc[0], d)
    
    return quote_datas

# --------------------------------
# 主程序
# --------------------------------
s = '002594.SZ'

# 先下载历史数据
print(f"正在下载 {s} 的历史数据...")
xtdata.download_history_data(s, '1d', '20100101', '')
print("下载完成")
print("=" * 60)

# 获取除权除息数据
dd = xtdata.get_divid_factors(s)
print("除权除息数据:")
print(dd)
print("=" * 60)

# 检查是否有除权除息数据
if dd is None or len(dd) == 0:
    print(f"警告: {s} 没有除权除息数据，无法进行复权计算")
    print("建议使用有分红送股记录的股票，如: 600000.SH (浦发银行)")
    exit(0)

# 复权计算用于处理价格字段
field_list = ['open', 'high', 'low', 'close']
datas_ori = xtdata.get_market_data(field_list, [s], '1d', dividend_type='none')['close'].T
print("原始数据:")
print(datas_ori.head(10))  # 只显示前10行
print(f"... (共 {len(datas_ori)} 行)")
print("=" * 60)

# 检查原始数据是否为空
if datas_ori.empty:
    print(f"错误: {s} 的原始数据为空，请先下载历史数据")
    exit(1)

# 等比前复权
try:
    datas_forward_ratio = process_forward_ratio(datas_ori, dd)
    print('等比前复权:')
    print(datas_forward_ratio.head(10))  # 只显示前10行
    print(f"... (共 {len(datas_forward_ratio)} 行)")
    print("=" * 60)
except Exception as e:
    print(f"等比前复权计算失败: {e}")
    print("=" * 60)

# 等比后复权
try:
    datas_backward_ratio = process_backward_ratio(datas_ori, dd)
    print('等比后复权:')
    print(datas_backward_ratio.head(10))  # 只显示前10行
    print(f"... (共 {len(datas_backward_ratio)} 行)")
    print("=" * 60)
except Exception as e:
    print(f"等比后复权计算失败: {e}")
    print("=" * 60)

# 前复权
try:
    datas_forward = process_forward(datas_ori, dd)
    print('前复权:')
    print(datas_forward.head(10))  # 只显示前10行
    print(f"... (共 {len(datas_forward)} 行)")
    print("=" * 60)
except Exception as e:
    print(f"前复权计算失败: {e}")
    print("=" * 60)

# 后复权
try:
    datas_backward = process_backward(datas_ori, dd)
    print('后复权:')
    print(datas_backward.head(10))  # 只显示前10行
    print(f"... (共 {len(datas_backward)} 行)")
    print("=" * 60)
except Exception as e:
    print(f"后复权计算失败: {e}")
    print("=" * 60)

print("✅ 复权计算完成")
