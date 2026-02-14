"""
格式转换器模块

提供DataFrame到多种格式的转换功能，支持：
- DataFrame（默认）
- Dict（字典列表）
- List（二维列表）
- JSON（JSON字符串）
"""

import pandas as pd
from typing import Union, List, Dict


# 支持的格式常量
SUPPORTED_FORMATS = ['dataframe', 'dict', 'list', 'json']


class FormatConverter:
    """数据格式转换器"""
    
    @staticmethod
    def validate_format(format_type: str) -> bool:
        """
        验证格式类型是否有效
        
        Args:
            format_type: 格式类型字符串
            
        Returns:
            bool: 如果格式有效返回True，否则返回False
        """
        return format_type in SUPPORTED_FORMATS
    
    @staticmethod
    def convert(df: pd.DataFrame, format_type: str) -> Union[pd.DataFrame, List[Dict], List[List], str]:
        """
        转换DataFrame到指定格式
        
        Args:
            df: 源DataFrame
            format_type: 目标格式 ('dataframe', 'dict', 'list', 'json')
            
        Returns:
            转换后的数据
            
        Raises:
            ValueError: 不支持的格式类型
        """
        if not FormatConverter.validate_format(format_type):
            raise ValueError(
                f"Unsupported format '{format_type}'. "
                f"Supported formats: {', '.join(SUPPORTED_FORMATS)}"
            )
        
        if format_type == 'dataframe':
            return df
        elif format_type == 'dict':
            return FormatConverter.to_dict(df)
        elif format_type == 'list':
            return FormatConverter.to_list(df)
        elif format_type == 'json':
            return FormatConverter.to_json(df)
    
    @staticmethod
    def to_dict(df: pd.DataFrame) -> List[Dict]:
        """
        转换为字典列表
        
        Args:
            df: 源DataFrame
            
        Returns:
            list of dict，每行一个字典
        """
        if df is None or df.empty:
            return []
        return df.to_dict('records')
    
    @staticmethod
    def to_list(df: pd.DataFrame) -> List[List]:
        """
        转换为二维列表
        
        Args:
            df: 源DataFrame
            
        Returns:
            list of list，第一行为列名，后续为数据行
        """
        if df is None or df.empty:
            return [df.columns.tolist()] if df is not None else []
        
        result = [df.columns.tolist()]
        result.extend(df.values.tolist())
        return result
    
    @staticmethod
    def to_json(df: pd.DataFrame) -> str:
        """
        转换为JSON字符串
        
        Args:
            df: 源DataFrame
            
        Returns:
            JSON字符串，records格式
        """
        if df is None or df.empty:
            return "[]"
        return df.to_json(orient='records', date_format='iso')
