# coding: utf-8
"""
数据输出模块
支持多种输出方式：屏幕打印、CSV文件、MySQL数据库
"""

import pandas as pd
import pymysql
from datetime import datetime
from pathlib import Path
from config import MYSQL_CONFIG


class DataOutput:
    """数据输出类"""
    
    def __init__(self, output_dir='output'):
        """
        初始化数据输出
        
        Args:
            output_dir: CSV文件输出目录
        """
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(exist_ok=True)
        self.db_conn = None
    
    def _connect_db(self):
        """连接数据库"""
        if self.db_conn is None:
            try:
                self.db_conn = pymysql.connect(**MYSQL_CONFIG)
                print("✓ 数据库连接成功")
            except Exception as e:
                print(f"✗ 数据库连接失败: {e}")
                raise
        return self.db_conn
    
    def _close_db(self):
        """关闭数据库连接"""
        if self.db_conn:
            self.db_conn.close()
            self.db_conn = None
    
    def output(self, data, output_type='print', filename=None, table_name=None, 
               title=None, max_rows=None):
        """
        输出数据
        
        Args:
            data: 要输出的数据（DataFrame、dict或其他可转换为DataFrame的数据）
            output_type: 输出类型，可选值：
                - 'print': 打印到屏幕（默认）
                - 'csv': 导出到CSV文件
                - 'mysql': 保存到MySQL数据库
                - 'all': 同时输出到所有目标
            filename: CSV文件名（不含扩展名），默认使用时间戳
            table_name: MySQL表名，默认使用filename
            title: 打印时的标题
            max_rows: 打印时最大显示行数，None表示全部显示
        
        Returns:
            bool: 是否成功
        """
        # 转换数据为DataFrame
        df = self._to_dataframe(data)
        
        if df is None or df.empty:
            print("⚠️  数据为空，无法输出")
            return False
        
        # 生成默认文件名
        if filename is None:
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            filename = f'data_{timestamp}'
        
        # 默认表名
        if table_name is None:
            table_name = filename.replace('-', '_').replace(' ', '_')
        
        # 根据输出类型执行相应操作
        success = True
        
        if output_type in ['print', 'all']:
            success &= self._print_data(df, title, max_rows)
        
        if output_type in ['csv', 'all']:
            success &= self._save_to_csv(df, filename)
        
        if output_type in ['mysql', 'all']:
            success &= self._save_to_mysql(df, table_name)
        
        return success
    
    def _to_dataframe(self, data):
        """
        将数据转换为DataFrame
        
        Args:
            data: 输入数据
            
        Returns:
            pd.DataFrame
        """
        if isinstance(data, pd.DataFrame):
            return data
        
        if isinstance(data, dict):
            # 处理嵌套字典（如xtdata返回的数据）
            if data and isinstance(next(iter(data.values())), pd.DataFrame):
                # 合并多个DataFrame
                dfs = []
                for key, df in data.items():
                    df_copy = df.copy()
                    if 'stock_code' not in df_copy.columns:
                        df_copy['stock_code'] = key
                    dfs.append(df_copy)
                return pd.concat(dfs, ignore_index=True) if dfs else None
            else:
                # 普通字典转DataFrame
                try:
                    return pd.DataFrame(data)
                except:
                    return pd.DataFrame([data])
        
        if isinstance(data, list):
            return pd.DataFrame(data)
        
        # 尝试直接转换
        try:
            return pd.DataFrame(data)
        except:
            print(f"⚠️  无法将数据类型 {type(data)} 转换为DataFrame")
            return None
    
    def _print_data(self, df, title=None, max_rows=None):
        """
        打印数据到屏幕
        
        Args:
            df: DataFrame
            title: 标题
            max_rows: 最大显示行数
            
        Returns:
            bool: 是否成功
        """
        try:
            print("\n" + "="*80)
            if title:
                print(f"📊 {title}")
            else:
                print("📊 数据输出")
            print("="*80)
            
            # 显示数据信息
            print(f"数据形状: {df.shape[0]} 行 × {df.shape[1]} 列")
            print(f"列名: {', '.join(df.columns.tolist())}")
            print("-"*80)
            
            # 设置pandas显示选项
            with pd.option_context('display.max_rows', max_rows,
                                   'display.max_columns', None,
                                   'display.width', None,
                                   'display.max_colwidth', 50):
                print(df)
            
            print("="*80)
            print(f"✓ 数据已打印到屏幕")
            return True
            
        except Exception as e:
            print(f"✗ 打印数据失败: {e}")
            return False
    
    def _save_to_csv(self, df, filename):
        """
        保存数据到CSV文件
        
        Args:
            df: DataFrame
            filename: 文件名（不含扩展名）
            
        Returns:
            bool: 是否成功
        """
        try:
            filepath = self.output_dir / f"{filename}.csv"
            df.to_csv(filepath, index=False, encoding='utf-8-sig')
            print(f"✓ 数据已保存到CSV: {filepath}")
            return True
            
        except Exception as e:
            print(f"✗ 保存CSV失败: {e}")
            return False
    
    def _save_to_mysql(self, df, table_name):
        """
        保存数据到MySQL数据库
        
        Args:
            df: DataFrame
            table_name: 表名
            
        Returns:
            bool: 是否成功
        """
        try:
            conn = self._connect_db()
            
            # 使用pandas的to_sql方法
            # if_exists='append': 追加数据
            # if_exists='replace': 替换表
            # if_exists='fail': 如果表存在则失败
            df.to_sql(
                name=table_name,
                con=conn,
                if_exists='append',
                index=False,
                chunksize=1000
            )
            
            print(f"✓ 数据已保存到MySQL表: {table_name} ({len(df)} 条记录)")
            return True
            
        except Exception as e:
            print(f"✗ 保存到MySQL失败: {e}")
            return False
        finally:
            self._close_db()
    
    def output_multiple(self, data_dict, output_type='print', prefix=None):
        """
        批量输出多个数据集
        
        Args:
            data_dict: 数据字典 {name: data}
            output_type: 输出类型
            prefix: 文件名/表名前缀
            
        Returns:
            dict: {name: success}
        """
        results = {}
        
        for name, data in data_dict.items():
            filename = f"{prefix}_{name}" if prefix else name
            title = f"{prefix} - {name}" if prefix else name
            
            success = self.output(
                data=data,
                output_type=output_type,
                filename=filename,
                table_name=filename,
                title=title
            )
            
            results[name] = success
        
        return results


# 便捷函数
def print_data(data, title=None, max_rows=None):
    """
    打印数据到屏幕
    
    Args:
        data: 数据
        title: 标题
        max_rows: 最大显示行数
    """
    output = DataOutput()
    return output.output(data, output_type='print', title=title, max_rows=max_rows)


def save_to_csv(data, filename=None):
    """
    保存数据到CSV
    
    Args:
        data: 数据
        filename: 文件名
    """
    output = DataOutput()
    return output.output(data, output_type='csv', filename=filename)


def save_to_mysql(data, table_name=None):
    """
    保存数据到MySQL
    
    Args:
        data: 数据
        table_name: 表名
    """
    output = DataOutput()
    return output.output(data, output_type='mysql', table_name=table_name)


def save_all(data, filename=None, table_name=None, title=None):
    """
    同时输出到所有目标
    
    Args:
        data: 数据
        filename: 文件名
        table_name: 表名
        title: 标题
    """
    output = DataOutput()
    return output.output(
        data,
        output_type='all',
        filename=filename,
        table_name=table_name,
        title=title
    )


if __name__ == "__main__":
    # 测试代码
    print("数据输出模块测试")
    print("="*80)
    
    # 创建测试数据
    test_data = pd.DataFrame({
        'stock_code': ['600000.SH', '000001.SZ', '000300.SH'],
        'stock_name': ['浦发银行', '平安银行', '沪深300'],
        'close_price': [10.5, 15.8, 3500.0],
        'volume': [1000000, 2000000, 500000]
    })
    
    # 测试打印
    print("\n1. 测试打印到屏幕:")
    print_data(test_data, title="测试数据")
    
    # 测试CSV
    print("\n2. 测试保存到CSV:")
    save_to_csv(test_data, filename="test_output")
    
    # 测试全部输出
    print("\n3. 测试全部输出:")
    save_all(test_data, filename="test_all", table_name="test_output", title="完整测试")
