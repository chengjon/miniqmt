# coding: utf-8
"""
XtQuant数据保存到MySQL数据库
将API获取的行情、财务等数据保存到MySQL数据库
"""

import pymysql
import pandas as pd
from datetime import datetime
import time
import json

# 导入配置
from config import MYSQL_CONFIG, TEST_STOCKS, KLINE_PERIODS, DATA_START_TIME, SAVE_FINANCIAL

# 导入xtquant
try:
    from xtquant import xtdata
    print("✓ 成功导入xtquant模块")
except ImportError as e:
    print(f"✗ 导入模块失败: {e}")
    exit(1)


class DatabaseManager:
    """数据库管理类"""
    
    def __init__(self, config):
        self.config = config
        self.conn = None
        self.cursor = None
    
    def connect(self):
        """连接数据库"""
        try:
            self.conn = pymysql.connect(**self.config)
            self.cursor = self.conn.cursor()
            print("✓ 数据库连接成功")
            return True
        except Exception as e:
            print(f"✗ 数据库连接失败: {e}")
            return False
    
    def close(self):
        """关闭连接"""
        if self.cursor:
            self.cursor.close()
        if self.conn:
            self.conn.close()

    
    def create_tables(self):
        """创建所有必要的数据表"""
        tables = {
            # 股票基本信息表
            'stock_info': """
                CREATE TABLE IF NOT EXISTS stock_info (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    stock_code VARCHAR(20) UNIQUE NOT NULL,
                    stock_name VARCHAR(100),
                    exchange VARCHAR(10),
                    instrument_type VARCHAR(50),
                    list_date DATE,
                    delist_date DATE,
                    update_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
                    INDEX idx_stock_code (stock_code),
                    INDEX idx_exchange (exchange)
                ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='股票基本信息表';
            """,
            
            # K线数据表
            'kline_data': """
                CREATE TABLE IF NOT EXISTS kline_data (
                    id BIGINT AUTO_INCREMENT PRIMARY KEY,
                    stock_code VARCHAR(20) NOT NULL,
                    trade_date DATE NOT NULL,
                    period VARCHAR(10) NOT NULL,
                    open_price DECIMAL(10,3),
                    high_price DECIMAL(10,3),
                    low_price DECIMAL(10,3),
                    close_price DECIMAL(10,3),
                    volume BIGINT,
                    amount DECIMAL(20,2),
                    update_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
                    UNIQUE KEY uk_stock_date_period (stock_code, trade_date, period),
                    INDEX idx_stock_code (stock_code),
                    INDEX idx_trade_date (trade_date)
                ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='K线数据表';
            """,

            
            # 分笔数据表
            'tick_data': """
                CREATE TABLE IF NOT EXISTS tick_data (
                    id BIGINT AUTO_INCREMENT PRIMARY KEY,
                    stock_code VARCHAR(20) NOT NULL,
                    tick_time DATETIME NOT NULL,
                    last_price DECIMAL(10,3),
                    bid_price DECIMAL(10,3),
                    ask_price DECIMAL(10,3),
                    volume BIGINT,
                    amount DECIMAL(20,2),
                    update_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    UNIQUE KEY uk_stock_time (stock_code, tick_time),
                    INDEX idx_stock_code (stock_code),
                    INDEX idx_tick_time (tick_time)
                ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='分笔数据表';
            """,
            
            # 财务数据表
            'financial_data': """
                CREATE TABLE IF NOT EXISTS financial_data (
                    id BIGINT AUTO_INCREMENT PRIMARY KEY,
                    stock_code VARCHAR(20) NOT NULL,
                    report_date DATE NOT NULL,
                    report_type VARCHAR(50),
                    total_assets DECIMAL(20,2),
                    total_liabilities DECIMAL(20,2),
                    net_assets DECIMAL(20,2),
                    revenue DECIMAL(20,2),
                    net_profit DECIMAL(20,2),
                    eps DECIMAL(10,4),
                    roe DECIMAL(10,4),
                    data_json TEXT,
                    update_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
                    UNIQUE KEY uk_stock_report (stock_code, report_date, report_type),
                    INDEX idx_stock_code (stock_code),
                    INDEX idx_report_date (report_date)
                ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='财务数据表';
            """,

            
            # 板块信息表
            'sector_info': """
                CREATE TABLE IF NOT EXISTS sector_info (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    sector_name VARCHAR(100) UNIQUE NOT NULL,
                    sector_type VARCHAR(50),
                    stock_count INT,
                    update_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
                    INDEX idx_sector_name (sector_name)
                ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='板块信息表';
            """,
            
            # 板块成分股表
            'sector_stocks': """
                CREATE TABLE IF NOT EXISTS sector_stocks (
                    id BIGINT AUTO_INCREMENT PRIMARY KEY,
                    sector_name VARCHAR(100) NOT NULL,
                    stock_code VARCHAR(20) NOT NULL,
                    update_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
                    UNIQUE KEY uk_sector_stock (sector_name, stock_code),
                    INDEX idx_sector_name (sector_name),
                    INDEX idx_stock_code (stock_code)
                ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='板块成分股表';
            """,
            
            # 交易日历表
            'trading_calendar': """
                CREATE TABLE IF NOT EXISTS trading_calendar (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    trade_date DATE UNIQUE NOT NULL,
                    exchange VARCHAR(10),
                    is_trading TINYINT DEFAULT 1,
                    update_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    INDEX idx_trade_date (trade_date),
                    INDEX idx_exchange (exchange)
                ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='交易日历表';
            """
        }
        
        try:
            for table_name, create_sql in tables.items():
                self.cursor.execute(create_sql)
                print(f"✓ 创建/检查表: {table_name}")
            self.conn.commit()
            return True
        except Exception as e:
            print(f"✗ 创建表失败: {e}")
            return False

    
    def save_stock_info(self, stock_code):
        """保存股票基本信息"""
        try:
            detail = xtdata.get_instrument_detail(stock_code)
            if not detail:
                print(f"  ⚠ {stock_code} 未获取到基本信息")
                return False
            
            sql = """
                INSERT INTO stock_info (stock_code, stock_name, exchange, instrument_type, list_date)
                VALUES (%s, %s, %s, %s, %s)
                ON DUPLICATE KEY UPDATE
                stock_name=VALUES(stock_name),
                exchange=VALUES(exchange),
                instrument_type=VALUES(instrument_type)
            """
            
            stock_name = detail.get('InstrumentName', '')
            exchange = detail.get('ExchangeID', '')
            instrument_type = detail.get('InstrumentID', '')
            list_date = detail.get('OpenDate', None)
            
            values = (
                stock_code,
                stock_name,
                exchange,
                instrument_type,
                list_date
            )
            
            self.cursor.execute(sql, values)
            self.conn.commit()
            
            # 输出详细信息
            print(f"  ✓ {stock_code}: {stock_name} ({exchange})")
            
            return True
        except Exception as e:
            print(f"✗ 保存股票信息失败 {stock_code}: {e}")
            return False
    
    def save_kline_data(self, stock_code, period='1d', start_time='', count=100):
        """保存K线数据"""
        try:
            # 获取K线数据
            data = xtdata.get_market_data(
                field_list=['open', 'high', 'low', 'close', 'volume', 'amount'],
                stock_list=[stock_code],
                period=period,
                start_time=start_time,
                count=count
            )
            
            if not data or 'close' not in data:
                print(f"  ⚠ {stock_code} {period} 未获取到数据")
                return False
            
            # 转换为DataFrame
            df = data['close'].T
            if df.empty:
                print(f"  ⚠ {stock_code} {period} 数据为空")
                return False
            
            sql = """
                INSERT INTO kline_data 
                (stock_code, trade_date, period, open_price, high_price, low_price, close_price, volume, amount)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
                ON DUPLICATE KEY UPDATE
                open_price=VALUES(open_price),
                high_price=VALUES(high_price),
                low_price=VALUES(low_price),
                close_price=VALUES(close_price),
                volume=VALUES(volume),
                amount=VALUES(amount)
            """
            
            saved_count = 0
            first_date = None
            last_date = None
            sample_data = None
            
            for date_idx in df.index:
                try:
                    trade_date = pd.to_datetime(str(date_idx)).date()
                    
                    if first_date is None:
                        first_date = trade_date
                    last_date = trade_date
                    
                    open_price = float(data['open'].loc[stock_code, date_idx]) if 'open' in data else None
                    high_price = float(data['high'].loc[stock_code, date_idx]) if 'high' in data else None
                    low_price = float(data['low'].loc[stock_code, date_idx]) if 'low' in data else None
                    close_price = float(data['close'].loc[stock_code, date_idx]) if 'close' in data else None
                    volume = int(data['volume'].loc[stock_code, date_idx]) if 'volume' in data else None
                    amount = float(data['amount'].loc[stock_code, date_idx]) if 'amount' in data else None
                    
                    # 保存第一条数据作为样例
                    if sample_data is None and close_price:
                        sample_data = {
                            'date': trade_date,
                            'open': open_price,
                            'high': high_price,
                            'low': low_price,
                            'close': close_price,
                            'volume': volume
                        }
                    
                    values = (
                        stock_code,
                        trade_date,
                        period,
                        open_price,
                        high_price,
                        low_price,
                        close_price,
                        volume,
                        amount
                    )
                    self.cursor.execute(sql, values)
                    saved_count += 1
                except Exception as e:
                    continue
            
            self.conn.commit()
            
            # 输出详细信息
            print(f"  ✓ {stock_code} {period}: {saved_count}条数据")
            if first_date and last_date:
                print(f"    日期范围: {first_date} 至 {last_date}")
            if sample_data:
                print(f"    样例数据: 日期={sample_data['date']}, "
                      f"开={sample_data['open']:.2f}, "
                      f"高={sample_data['high']:.2f}, "
                      f"低={sample_data['low']:.2f}, "
                      f"收={sample_data['close']:.2f}, "
                      f"量={sample_data['volume']:,}")
            
            return True
        except Exception as e:
            print(f"✗ 保存K线数据失败 {stock_code}: {e}")
            return False

    
    def save_tick_data(self, stock_code):
        """保存分笔数据"""
        try:
            tick_data = xtdata.get_full_tick([stock_code])
            if not tick_data or stock_code not in tick_data:
                print(f"  ⚠ {stock_code} 未获取到分笔数据")
                return False
            
            tick = tick_data[stock_code]
            
            sql = """
                INSERT INTO tick_data 
                (stock_code, tick_time, last_price, bid_price, ask_price, volume, amount)
                VALUES (%s, %s, %s, %s, %s, %s, %s)
                ON DUPLICATE KEY UPDATE
                last_price=VALUES(last_price),
                bid_price=VALUES(bid_price),
                ask_price=VALUES(ask_price),
                volume=VALUES(volume),
                amount=VALUES(amount)
            """
            
            tick_time = datetime.fromtimestamp(tick.get('time', 0) / 1000)
            last_price = tick.get('lastPrice', 0)
            bid_price = tick.get('bidPrice', [0])[0] if tick.get('bidPrice') else 0
            ask_price = tick.get('askPrice', [0])[0] if tick.get('askPrice') else 0
            volume = tick.get('volume', 0)
            amount = tick.get('amount', 0)
            
            values = (
                stock_code,
                tick_time,
                last_price,
                bid_price,
                ask_price,
                volume,
                amount
            )
            
            self.cursor.execute(sql, values)
            self.conn.commit()
            
            # 输出详细信息
            print(f"  ✓ {stock_code} 分笔数据")
            print(f"    时间={tick_time.strftime('%Y-%m-%d %H:%M:%S')}, "
                  f"最新价={last_price:.2f}, "
                  f"买一={bid_price:.2f}, "
                  f"卖一={ask_price:.2f}, "
                  f"成交量={volume:,}")
            
            return True
        except Exception as e:
            print(f"✗ 保存分笔数据失败 {stock_code}: {e}")
            return False
    
    def save_financial_data(self, stock_code):
        """保存财务数据"""
        try:
            print(f"  正在获取 {stock_code} 财务数据...")
            data = xtdata.get_financial_data(
                stock_list=[stock_code],
                table_list=['Balance', 'Income'],
                start_time='20200101'
            )
            
            if not data:
                print(f"  ⚠ {stock_code} 未获取到财务数据")
                return False
            
            sql = """
                INSERT INTO financial_data 
                (stock_code, report_date, report_type, data_json)
                VALUES (%s, %s, %s, %s)
                ON DUPLICATE KEY UPDATE
                data_json=VALUES(data_json)
            """
            
            saved_count = 0
            report_dates = []
            sample_data = None
            
            for table_name, table_data in data.items():
                if stock_code in table_data:
                    df = table_data[stock_code]
                    for date_idx in df.index:
                        try:
                            report_date = pd.to_datetime(str(date_idx)).date()
                            report_dates.append(report_date)
                            data_dict = df.loc[date_idx].to_dict()
                            
                            # 保存第一条数据作为样例
                            if sample_data is None:
                                sample_data = {
                                    'date': report_date,
                                    'type': table_name,
                                    'fields': len(data_dict)
                                }
                            
                            values = (
                                stock_code,
                                report_date,
                                table_name,
                                json.dumps(data_dict, ensure_ascii=False)
                            )
                            self.cursor.execute(sql, values)
                            saved_count += 1
                        except Exception as e:
                            continue
            
            self.conn.commit()
            
            # 输出详细信息
            print(f"  ✓ {stock_code} 财务数据: {saved_count}条记录")
            if report_dates:
                report_dates.sort()
                print(f"    报告期范围: {report_dates[0]} 至 {report_dates[-1]}")
            if sample_data:
                print(f"    样例: {sample_data['date']} {sample_data['type']} ({sample_data['fields']}个字段)")
            
            return True
        except Exception as e:
            print(f"✗ 保存财务数据失败 {stock_code}: {e}")
            return False

    
    def save_sector_data(self):
        """保存板块数据"""
        try:
            # 下载板块数据
            print("  正在下载板块数据...")
            xtdata.download_sector_data()
            
            # 获取板块列表
            sectors = xtdata.get_sector_list()
            print(f"  ✓ 获取到 {len(sectors)} 个板块")
            
            # 显示前5个板块作为示例
            if sectors:
                print(f"  示例板块: {', '.join(sectors[:5])}")
            
            sql_sector = """
                INSERT INTO sector_info (sector_name, stock_count)
                VALUES (%s, %s)
                ON DUPLICATE KEY UPDATE
                stock_count=VALUES(stock_count)
            """
            
            sql_stocks = """
                INSERT INTO sector_stocks (sector_name, stock_code)
                VALUES (%s, %s)
                ON DUPLICATE KEY UPDATE
                update_time=CURRENT_TIMESTAMP
            """
            
            saved_sectors = 0
            total_stocks = 0
            
            for sector in sectors:
                try:
                    # 获取板块成分股
                    stocks = xtdata.get_stock_list_in_sector(sector)
                    
                    # 保存板块信息
                    self.cursor.execute(sql_sector, (sector, len(stocks)))
                    
                    # 保存成分股
                    for stock in stocks:
                        self.cursor.execute(sql_stocks, (sector, stock))
                    
                    self.conn.commit()
                    saved_sectors += 1
                    total_stocks += len(stocks)
                    
                    # 每10个板块输出一次进度
                    if saved_sectors % 10 == 0:
                        print(f"  进度: 已保存 {saved_sectors}/{len(sectors)} 个板块")
                    
                except Exception as e:
                    print(f"  ⚠ 保存板块 {sector} 失败: {e}")
                    continue
            
            print(f"  ✓ 板块数据保存完成: {saved_sectors} 个板块, {total_stocks} 只股票")
            return True
        except Exception as e:
            print(f"✗ 保存板块数据失败: {e}")
            return False
    
    def save_trading_calendar(self, exchange='SH', start_time='20200101', end_time='20251231'):
        """保存交易日历"""
        try:
            print(f"  正在获取 {exchange} 交易日历...")
            dates = xtdata.get_trading_dates(exchange, start_time, end_time)
            
            if not dates:
                print(f"  ⚠ 未获取到 {exchange} 的交易日数据")
                return False
            
            print(f"  ✓ 获取到 {len(dates)} 个交易日")
            
            # 显示日期范围
            if dates:
                first_date = str(dates[0])
                last_date = str(dates[-1])
                print(f"  日期范围: {first_date} 至 {last_date}")
            
            sql = """
                INSERT INTO trading_calendar (trade_date, exchange, is_trading)
                VALUES (%s, %s, %s)
                ON DUPLICATE KEY UPDATE
                is_trading=VALUES(is_trading)
            """
            
            count = 0
            for date_str in dates:
                try:
                    trade_date = pd.to_datetime(str(date_str)).date()
                    self.cursor.execute(sql, (trade_date, exchange, 1))
                    count += 1
                except Exception as e:
                    continue
            
            self.conn.commit()
            print(f"  ✓ 保存交易日历: {exchange} ({count}天)")
            return True
        except Exception as e:
            print(f"✗ 保存交易日历失败: {e}")
            return False


class DataSaver:
    """数据保存主类"""
    
    def __init__(self):
        self.db = DatabaseManager(MYSQL_CONFIG)
    
    def initialize(self):
        """初始化数据库"""
        if not self.db.connect():
            return False
        
        if not self.db.create_tables():
            return False
        
        return True
    
    def save_all_data(self, stock_list, periods=['1d'], save_financial=True):
        """保存所有数据"""
        print("\n" + "="*60)
        print("开始保存数据到数据库")
        print("="*60)
        print(f"股票列表: {', '.join(stock_list)}")
        print(f"K线周期: {', '.join(periods)}")
        print(f"保存财务数据: {'是' if save_financial else '否'}")
        print("="*60)
        
        # 1. 保存板块数据
        print("\n[1/5] 保存板块数据")
        print("-" * 60)
        self.db.save_sector_data()
        
        # 2. 保存交易日历
        print("\n[2/5] 保存交易日历")
        print("-" * 60)
        self.db.save_trading_calendar('SH')
        self.db.save_trading_calendar('SZ')
        
        # 3. 保存股票基本信息
        print(f"\n[3/5] 保存股票基本信息")
        print("-" * 60)
        for i, stock in enumerate(stock_list, 1):
            print(f"[{i}/{len(stock_list)}] {stock}")
            self.db.save_stock_info(stock)
            time.sleep(0.1)
        
        # 4. 保存K线数据
        print(f"\n[4/5] 保存K线数据")
        print("-" * 60)
        for period in periods:
            print(f"\n周期: {period}")
            for i, stock in enumerate(stock_list, 1):
                print(f"[{i}/{len(stock_list)}] 正在处理 {stock}...")
                # 先下载数据
                xtdata.download_history_data(stock, period=period, start_time=DATA_START_TIME)
                # 保存到数据库
                self.db.save_kline_data(stock, period=period, count=100)
                time.sleep(0.1)
        
        # 5. 保存财务数据
        if save_financial:
            print(f"\n[5/5] 保存财务数据")
            print("-" * 60)
            print("正在下载财务数据...")
            xtdata.download_financial_data(stock_list)
            for i, stock in enumerate(stock_list, 1):
                print(f"[{i}/{len(stock_list)}] {stock}")
                self.db.save_financial_data(stock)
                time.sleep(0.1)
        
        print("\n" + "="*60)
        print("✅ 数据保存完成！")
        print("="*60)
    
    def save_realtime_data(self, stock_list):
        """保存实时数据（分笔）"""
        print("\n" + "="*60)
        print("保存实时分笔数据")
        print("="*60)
        for i, stock in enumerate(stock_list, 1):
            print(f"[{i}/{len(stock_list)}] {stock}")
            self.db.save_tick_data(stock)
            time.sleep(0.1)
        print("="*60)
    
    def close(self):
        """关闭连接"""
        self.db.close()
        print("\n✓ 数据库连接已关闭")


def main():
    """主函数"""
    print("="*60)
    print("XtQuant数据保存到MySQL数据库")
    print("="*60)
    print(f"开始时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    # 创建数据保存器
    saver = DataSaver()
    
    # 初始化
    if not saver.initialize():
        print("初始化失败，退出程序")
        return
    
    try:
        # 保存所有数据
        saver.save_all_data(
            stock_list=TEST_STOCKS,
            periods=KLINE_PERIODS,
            save_financial=SAVE_FINANCIAL
        )
        
        # 保存实时数据
        saver.save_realtime_data(TEST_STOCKS)
        
    except Exception as e:
        print(f"\n✗ 发生错误: {e}")
    finally:
        saver.close()
    
    print(f"\n结束时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("="*60)


if __name__ == "__main__":
    main()
