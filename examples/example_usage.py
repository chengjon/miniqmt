# coding: utf-8
"""
数据获取使用示例
演示如何使用data_fetcher模块获取数据并输出到不同目标
"""

from data_fetcher import DataFetcher
from config import TEST_STOCKS

def example_1_print_to_screen():
    """示例1: 打印到屏幕（默认）"""
    print("\n" + "="*80)
    print("示例1: 获取行情数据并打印到屏幕")
    print("="*80)
    
    fetcher = DataFetcher()
    
    # 获取最近5天的日线数据
    df = fetcher.get_market_data(
        stock_list=TEST_STOCKS,
        period='1d',
        count=5,
        output_type='print'  # 默认值，可以省略
    )
    
    return df


def example_2_save_to_csv():
    """示例2: 保存到CSV文件"""
    print("\n" + "="*80)
    print("示例2: 获取行情数据并保存到CSV")
    print("="*80)
    
    fetcher = DataFetcher()
    
    # 获取数据并保存到CSV
    df = fetcher.get_market_data(
        stock_list=TEST_STOCKS,
        period='1d',
        count=10,
        output_type='csv',
        filename='daily_market_data'  # 文件名，会自动添加.csv扩展名
    )
    
    print(f"\n文件已保存到: output/daily_market_data.csv")
    
    return df


def example_3_save_to_mysql():
    """示例3: 保存到MySQL数据库"""
    print("\n" + "="*80)
    print("示例3: 获取行情数据并保存到MySQL")
    print("="*80)
    
    fetcher = DataFetcher()
    
    # 获取数据并保存到MySQL
    df = fetcher.get_market_data(
        stock_list=TEST_STOCKS,
        period='1d',
        count=10,
        output_type='mysql',
        table_name='market_data_1d'  # 表名
    )
    
    print(f"\n数据已保存到MySQL表: market_data_1d")
    
    return df


def example_4_save_all():
    """示例4: 同时输出到所有目标"""
    print("\n" + "="*80)
    print("示例4: 获取行情数据并同时输出到屏幕、CSV和MySQL")
    print("="*80)
    
    fetcher = DataFetcher()
    
    # 同时输出到所有目标
    df = fetcher.get_market_data(
        stock_list=TEST_STOCKS,
        period='1d',
        count=10,
        output_type='all',  # 同时输出到所有目标
        filename='complete_market_data',
        table_name='market_data_complete'
    )
    
    print(f"\n数据已输出到:")
    print(f"  - 屏幕")
    print(f"  - CSV文件: output/complete_market_data.csv")
    print(f"  - MySQL表: market_data_complete")
    
    return df


def example_5_financial_data():
    """示例5: 获取财务数据"""
    print("\n" + "="*80)
    print("示例5: 获取财务数据")
    print("="*80)
    
    fetcher = DataFetcher()
    
    # 获取财务数据
    df = fetcher.get_financial_data(
        stock_list=['600000.SH'],
        table_list=['Balance', 'Income'],
        start_time='20230101',
        output_type='all',
        filename='financial_data',
        table_name='financial_data_output'
    )
    
    return df


def example_6_sector_stocks():
    """示例6: 获取板块成分股"""
    print("\n" + "="*80)
    print("示例6: 获取板块成分股")
    print("="*80)
    
    fetcher = DataFetcher()
    
    # 获取沪深300成分股
    df = fetcher.get_sector_stocks(
        sector_name='沪深300',
        output_type='csv',
        filename='hs300_stocks'
    )
    
    return df


def example_7_trading_calendar():
    """示例7: 获取交易日历"""
    print("\n" + "="*80)
    print("示例7: 获取交易日历")
    print("="*80)
    
    fetcher = DataFetcher()
    
    # 获取2024年的交易日历
    df = fetcher.get_trading_dates(
        exchange='SH',
        start_time='20240101',
        end_time='20241231',
        output_type='all',
        filename='trading_calendar_2024',
        table_name='trading_calendar_output'
    )
    
    return df


def example_8_instrument_detail():
    """示例8: 获取合约详细信息"""
    print("\n" + "="*80)
    print("示例8: 获取合约详细信息")
    print("="*80)
    
    fetcher = DataFetcher()
    
    # 获取股票详细信息
    df = fetcher.get_instrument_detail(
        stock_code='600000.SH',
        output_type='print'
    )
    
    return df


def example_9_custom_fields():
    """示例9: 自定义字段"""
    print("\n" + "="*80)
    print("示例9: 获取自定义字段的行情数据")
    print("="*80)
    
    fetcher = DataFetcher()
    
    # 只获取收盘价和成交量
    df = fetcher.get_market_data(
        stock_list=TEST_STOCKS,
        period='1d',
        count=5,
        field_list=['close', 'volume'],  # 自定义字段
        output_type='print'
    )
    
    return df


def example_10_minute_data():
    """示例10: 获取分钟数据"""
    print("\n" + "="*80)
    print("示例10: 获取分钟K线数据")
    print("="*80)
    
    fetcher = DataFetcher()
    
    # 获取1分钟K线数据
    df = fetcher.get_market_data(
        stock_list=['600000.SH'],
        period='1m',
        count=60,  # 最近60分钟
        output_type='csv',
        filename='minute_data_1m'
    )
    
    return df


def run_all_examples():
    """运行所有示例"""
    print("\n" + "="*80)
    print("XtQuant数据获取使用示例")
    print("="*80)
    
    examples = [
        ("打印到屏幕", example_1_print_to_screen),
        ("保存到CSV", example_2_save_to_csv),
        ("保存到MySQL", example_3_save_to_mysql),
        ("同时输出到所有目标", example_4_save_all),
        ("获取财务数据", example_5_financial_data),
        ("获取板块成分股", example_6_sector_stocks),
        ("获取交易日历", example_7_trading_calendar),
        ("获取合约详细信息", example_8_instrument_detail),
        ("自定义字段", example_9_custom_fields),
        ("获取分钟数据", example_10_minute_data),
    ]
    
    print("\n可用示例:")
    for i, (name, _) in enumerate(examples, 1):
        print(f"  {i}. {name}")
    
    print("\n请选择要运行的示例（输入数字，0表示全部运行）:")
    try:
        choice = input(">>> ")
        choice = int(choice)
        
        if choice == 0:
            # 运行所有示例
            for name, func in examples:
                try:
                    func()
                except Exception as e:
                    print(f"✗ 示例 '{name}' 执行失败: {e}")
        elif 1 <= choice <= len(examples):
            # 运行选定的示例
            name, func = examples[choice - 1]
            func()
        else:
            print("无效的选择")
    
    except KeyboardInterrupt:
        print("\n\n用户取消操作")
    except Exception as e:
        print(f"\n✗ 发生错误: {e}")


if __name__ == "__main__":
    # 运行示例选择器
    run_all_examples()
    
    # 或者直接运行特定示例
    # example_1_print_to_screen()
    # example_2_save_to_csv()
    # example_4_save_all()
