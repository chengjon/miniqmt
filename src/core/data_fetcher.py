# coding: utf-8
"""
数据获取模块
封装XtQuant API的数据获取功能，支持多种输出方式
"""

import pandas as pd
from datetime import datetime
from data_output import DataOutput
from format_converter import FormatConverter

try:
    from xtquant import xtdata
    print("✓ 成功导入xtquant模块")
except ImportError as e:
    print(f"✗ 导入xtquant模块失败: {e}")
    xtdata = None


class DataFetcher:
    """数据获取类"""
    
    def __init__(self, output_dir='output'):
        """
        初始化数据获取器
        
        Args:
            output_dir: 输出目录
        """
        self.output = DataOutput(output_dir)
        
        if xtdata is None:
            raise ImportError("xtquant模块未安装或导入失败")
    
    def get_market_data(self, stock_list, period='1d', start_time='', end_time='', 
                           count=-1, field_list=None, output_type='print', 
                           filename=None, table_name=None, return_format='dataframe'):
            """
            获取行情数据

            Args:
                stock_list: 股票代码列表
                period: 周期（1d, 1m, 5m等）
                start_time: 起始时间
                end_time: 结束时间
                count: 数据条数
                field_list: 字段列表，None表示全部字段
                output_type: 输出类型 ('print', 'csv', 'mysql', 'all')
                filename: CSV文件名
                table_name: MySQL表名
                return_format: 返回格式
                    - 'dataframe': pandas DataFrame（默认）
                    - 'dict': 字典列表 [{col1: val1, col2: val2}, ...]
                    - 'list': 二维列表 [[col1, col2, ...], [val1, val2, ...], ...]
                    - 'json': JSON字符串

            Returns:
                根据return_format返回相应格式的数据
            """
            print(f"\n正在获取行情数据...")
            print(f"股票: {stock_list}")
            print(f"周期: {period}")
            print(f"时间范围: {start_time or '最早'} ~ {end_time or '最新'}")
            print(f"数据条数: {count if count > 0 else '全部'}")

            try:
                # 获取数据
                if field_list is None:
                    field_list = ['open', 'high', 'low', 'close', 'volume', 'amount']

                data = xtdata.get_market_data(
                    field_list=field_list,
                    stock_list=stock_list,
                    period=period,
                    start_time=start_time,
                    end_time=end_time,
                    count=count
                )

                if not data:
                    print("✗ 未获取到数据")
                    return None

                # 转换为DataFrame
                df = self._convert_market_data(data, stock_list)

                if df is None or df.empty:
                    print("✗ 数据转换失败或为空")
                    return None

                print(f"✓ 成功获取 {len(df)} 条数据")

                # 输出数据
                if filename is None:
                    filename = f"market_data_{period}_{datetime.now().strftime('%Y%m%d_%H%M%S')}"

                if table_name is None:
                    table_name = f"market_data_{period}"

                title = f"行情数据 - {period}"

                self.output.output(
                    data=df,
                    output_type=output_type,
                    filename=filename,
                    table_name=table_name,
                    title=title
                )

                # 转换为指定格式
                return FormatConverter.convert(df, return_format)

            except Exception as e:
                print(f"✗ 获取行情数据失败: {e}")
                return None

    
    def _convert_market_data(self, data, stock_list):
        """
        转换行情数据为DataFrame
        
        Args:
            data: xtdata返回的数据
            stock_list: 股票列表
            
        Returns:
            DataFrame
        """
        try:
            # 获取第一个字段的数据来确定时间索引
            first_field = list(data.keys())[0]
            df_template = data[first_field]
            
            # 创建结果列表
            records = []
            
            # 遍历每个股票
            for stock in stock_list:
                if stock not in df_template.index:
                    continue
                
                # 遍历每个时间点
                for date_idx in df_template.columns:
                    record = {
                        'stock_code': stock,
                        'trade_date': pd.to_datetime(str(date_idx))
                    }
                    
                    # 添加各字段数据
                    for field, df in data.items():
                        try:
                            value = df.loc[stock, date_idx]
                            record[field] = value
                        except:
                            record[field] = None
                    
                    records.append(record)
            
            # 转换为DataFrame
            result_df = pd.DataFrame(records)
            
            # 排序
            if not result_df.empty:
                result_df = result_df.sort_values(['stock_code', 'trade_date'])
                result_df = result_df.reset_index(drop=True)
            
            return result_df
            
        except Exception as e:
            print(f"✗ 数据转换失败: {e}")
            return None
    
    def get_financial_data(self, stock_list, table_list=None, start_time='', 
                          end_time='', output_type='print', filename=None, 
                          table_name=None, return_format='dataframe'):
        """
        获取财务数据
        
        Args:
            stock_list: 股票代码列表
            table_list: 报表类型列表 ['Balance', 'Income', 'CashFlow']
            start_time: 起始时间
            end_time: 结束时间
            output_type: 输出类型
            filename: CSV文件名
            table_name: MySQL表名
            return_format: 返回格式
                - 'dataframe': pandas DataFrame（默认）
                - 'dict': 字典列表 [{col1: val1, col2: val2}, ...]
                - 'list': 二维列表 [[col1, col2, ...], [val1, val2, ...], ...]
                - 'json': JSON字符串
            
        Returns:
            根据return_format返回相应格式的数据
        """
        print(f"\n正在获取财务数据...")
        print(f"股票: {stock_list}")
        print(f"报表类型: {table_list or '全部'}")
        
        try:
            if table_list is None:
                table_list = ['Balance', 'Income', 'CashFlow']
            
            data = xtdata.get_financial_data(
                stock_list=stock_list,
                table_list=table_list,
                start_time=start_time,
                end_time=end_time
            )
            
            if not data:
                print("✗ 未获取到财务数据")
                return None
            
            # 转换为DataFrame
            df = self._convert_financial_data(data, stock_list)
            
            if df is None or df.empty:
                print("✗ 财务数据转换失败或为空")
                return None
            
            print(f"✓ 成功获取 {len(df)} 条财务数据")
            
            # 输出数据
            if filename is None:
                filename = f"financial_data_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
            
            if table_name is None:
                table_name = "financial_data"
            
            self.output.output(
                data=df,
                output_type=output_type,
                filename=filename,
                table_name=table_name,
                title="财务数据"
            )
            
            return FormatConverter.convert(df, return_format)
            
        except Exception as e:
            print(f"✗ 获取财务数据失败: {e}")
            return None
    
    def _convert_financial_data(self, data, stock_list):
        """转换财务数据为DataFrame"""
        try:
            records = []
            
            for table_name, table_data in data.items():
                for stock in stock_list:
                    if stock not in table_data:
                        continue
                    
                    df = table_data[stock]
                    for date_idx in df.index:
                        record = {
                            'stock_code': stock,
                            'report_date': pd.to_datetime(str(date_idx)),
                            'report_type': table_name
                        }
                        
                        # 添加财务指标
                        for col in df.columns:
                            record[col] = df.loc[date_idx, col]
                        
                        records.append(record)
            
            result_df = pd.DataFrame(records)
            
            if not result_df.empty:
                result_df = result_df.sort_values(['stock_code', 'report_date'])
                result_df = result_df.reset_index(drop=True)
            
            return result_df
            
        except Exception as e:
            print(f"✗ 财务数据转换失败: {e}")
            return None
    
    def get_sector_stocks(self, sector_name, output_type='print', 
                             filename=None, table_name=None, return_format='dataframe'):
            """
            获取板块成分股

            Args:
                sector_name: 板块名称
                output_type: 输出类型 ('print', 'csv', 'mysql', 'all')
                filename: CSV文件名
                table_name: MySQL表名
                return_format: 返回格式
                    - 'dataframe': pandas DataFrame（默认）
                    - 'dict': 字典列表 [{col1: val1, col2: val2}, ...]
                    - 'list': 二维列表 [[col1, col2, ...], [val1, val2, ...], ...]
                    - 'json': JSON字符串

            Returns:
                根据return_format返回相应格式的数据
            """
            print(f"\n正在获取板块成分股...")
            print(f"板块: {sector_name}")

            try:
                stocks = xtdata.get_stock_list_in_sector(sector_name)

                if not stocks:
                    print("✗ 未获取到成分股")
                    return None

                # 转换为DataFrame
                df = pd.DataFrame({
                    'sector_name': [sector_name] * len(stocks),
                    'stock_code': stocks
                })

                print(f"✓ 成功获取 {len(df)} 只成分股")

                # 输出数据
                if filename is None:
                    filename = f"sector_{sector_name}_{datetime.now().strftime('%Y%m%d_%H%M%S')}"

                if table_name is None:
                    table_name = "sector_stocks"

                self.output.output(
                    data=df,
                    output_type=output_type,
                    filename=filename,
                    table_name=table_name,
                    title=f"板块成分股 - {sector_name}"
                )

                # 转换为指定格式
                return FormatConverter.convert(df, return_format)

            except Exception as e:
                print(f"✗ 获取板块成分股失败: {e}")
                return None

    
    def get_trading_dates(self, exchange='SH', start_time='', end_time='',
                         output_type='print', filename=None, table_name=None,
                         return_format='dataframe'):
        """
        获取交易日历
        
        Args:
            exchange: 交易所代码
            start_time: 起始时间
            end_time: 结束时间
            output_type: 输出类型
            filename: CSV文件名
            table_name: MySQL表名
            return_format: 返回格式
                - 'dataframe': pandas DataFrame（默认）
                - 'dict': 字典列表 [{col1: val1, col2: val2}, ...]
                - 'list': 二维列表 [[col1, col2, ...], [val1, val2, ...], ...]
                - 'json': JSON字符串
            
        Returns:
            根据return_format返回相应格式的数据
        """
        print(f"\n正在获取交易日历...")
        print(f"交易所: {exchange}")
        print(f"时间范围: {start_time or '最早'} ~ {end_time or '最新'}")
        
        try:
            dates = xtdata.get_trading_dates(exchange, start_time, end_time)
            
            if not dates:
                print("✗ 未获取到交易日")
                return None
            
            # 转换为DataFrame
            df = pd.DataFrame({
                'exchange': [exchange] * len(dates),
                'trade_date': [pd.to_datetime(str(d)) for d in dates],
                'is_trading': [1] * len(dates)
            })
            
            print(f"✓ 成功获取 {len(df)} 个交易日")
            
            # 输出数据
            if filename is None:
                filename = f"trading_dates_{exchange}_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
            
            if table_name is None:
                table_name = "trading_calendar"
            
            self.output.output(
                data=df,
                output_type=output_type,
                filename=filename,
                table_name=table_name,
                title=f"交易日历 - {exchange}"
            )
            
            # 转换为指定格式
            return FormatConverter.convert(df, return_format)
            
        except Exception as e:
            print(f"✗ 获取交易日历失败: {e}")
            return None
    
    def get_instrument_detail(self, stock_code, output_type='print',
                             filename=None, table_name=None, return_format='dataframe'):
        """
        获取合约详细信息
        
        Args:
            stock_code: 股票代码
            output_type: 输出类型
            filename: CSV文件名
            table_name: MySQL表名
            return_format: 返回格式
                - 'dataframe': pandas DataFrame（默认）
                - 'dict': 字典列表 [{col1: val1, col2: val2}, ...]
                - 'list': 二维列表 [[col1, col2, ...], [val1, val2, ...], ...]
                - 'json': JSON字符串
            
        Returns:
            根据return_format返回相应格式的数据
        """
        print(f"\n正在获取合约信息...")
        print(f"股票: {stock_code}")
        
        try:
            detail = xtdata.get_instrument_detail(stock_code)
            
            if not detail:
                print("✗ 未获取到合约信息")
                return None
            
            # 转换为DataFrame
            df = pd.DataFrame([detail])
            df.insert(0, 'stock_code', stock_code)
            
            print(f"✓ 成功获取合约信息")
            
            # 输出数据
            if filename is None:
                filename = f"instrument_{stock_code}_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
            
            if table_name is None:
                table_name = "stock_info"
            
            self.output.output(
                data=df,
                output_type=output_type,
                filename=filename,
                table_name=table_name,
                title=f"合约信息 - {stock_code}"
            )
            
            # 转换为指定格式
            return FormatConverter.convert(df, return_format)
            
        except Exception as e:
            print(f"✗ 获取合约信息失败: {e}")
            return None


# 便捷函数
def fetch_market_data(stock_list, period='1d', output_type='print', **kwargs):
    """获取行情数据的便捷函数"""
    fetcher = DataFetcher()
    return fetcher.get_market_data(stock_list, period, output_type=output_type, **kwargs)


def fetch_financial_data(stock_list, output_type='print', **kwargs):
    """获取财务数据的便捷函数"""
    fetcher = DataFetcher()
    return fetcher.get_financial_data(stock_list, output_type=output_type, **kwargs)


def fetch_sector_stocks(sector_name, output_type='print', **kwargs):
    """获取板块成分股的便捷函数"""
    fetcher = DataFetcher()
    return fetcher.get_sector_stocks(sector_name, output_type=output_type, **kwargs)


if __name__ == "__main__":
    print("数据获取模块测试")
    print("="*80)
    
    # 测试股票列表
    test_stocks = ['600000.SH', '000001.SZ']
    
    # 创建数据获取器
    fetcher = DataFetcher()
    
    # 测试1: 获取行情数据并打印
    print("\n【测试1】获取行情数据 - 打印到屏幕")
    fetcher.get_market_data(
        stock_list=test_stocks,
        period='1d',
        count=5,
        output_type='print'
    )
    
    # 测试2: 获取行情数据并保存到CSV
    print("\n【测试2】获取行情数据 - 保存到CSV")
    fetcher.get_market_data(
        stock_list=test_stocks,
        period='1d',
        count=5,
        output_type='csv',
        filename='test_market_data'
    )
    
    # 测试3: 获取板块成分股
    print("\n【测试3】获取板块成分股")
    fetcher.get_sector_stocks(
        sector_name='沪深300',
        output_type='print'
    )
