import pandas as pd
import numpy as np
from .ocr_engine import OCREngine

class DataParser:
    """
    数据解析器，负责将OCR结果解析为结构化数据
    """
    
    def __init__(self):
        self.ocr_engine = OCREngine()
    
    def parse_from_screenshot(self, screenshot_path):
        """
        从截图解析股票数据
        
        Args:
            screenshot_path: 截图路径
            
        Returns:
            pd.DataFrame: 结构化的股票数据
        """
        # 识别文本
        text = self.ocr_engine.recognize_text(screenshot_path)
        
        # 清洗文本
        cleaned_text = self.ocr_engine.clean_text(text)
        
        # 提取股票信息
        stock_info = self.ocr_engine.extract_stock_info(cleaned_text)
        
        # 构建DataFrame
        df = pd.DataFrame([stock_info])
        
        # 数据类型转换
        numeric_cols = ['price', 'change', 'volume']
        for col in numeric_cols:
            if col in df.columns:
                df[col] = pd.to_numeric(df[col], errors='coerce')
        
        return df
    
    def create_sample_data(self, code, name):
        """
        创建示例数据（用于测试）
        
        Args:
            code: 股票代码
            name: 股票名称
            
        Returns:
            pd.DataFrame: 示例股票数据
        """
        # 生成日期
        dates = pd.date_range(start='2024-01-01', periods=30, freq='B')
        
        # 生成随机价格数据
        np.random.seed(42)
        close = 100 + np.cumsum(np.random.randn(30))
        open_ = close.shift(1).fillna(100)
        high = close + np.random.rand(30) * 2
        low = close - np.random.rand(30) * 2
        volume = np.random.randint(1000000, 10000000, size=30)
        
        # 构建DataFrame
        df = pd.DataFrame({
            'date': dates,
            'open': open_,
            'high': high,
            'low': low,
            'close': close,
            'volume': volume
        })
        
        # 添加股票代码和名称
        df['code'] = code
        df['name'] = name
        
        # 设置日期为索引
        df.set_index('date', inplace=True)
        
        return df
