import unittest
import pandas as pd
import numpy as np
from src.data_parser import DataParser
from src.analysis import TechnicalAnalyzer

class TestAnalyzer(unittest.TestCase):
    """
    测试技术分析功能
    """
    
    def setUp(self):
        """
        设置测试数据
        """
        self.parser = DataParser()
        self.analyzer = TechnicalAnalyzer()
        self.df = self.parser.create_sample_data('600000', '浦发银行')
    
    def test_calculate_ma(self):
        """
        测试移动平均线计算
        """
        df = self.analyzer.calculate_ma(self.df)
        self.assertIn('MA5', df.columns)
        self.assertIn('MA10', df.columns)
        self.assertIn('MA20', df.columns)
    
    def test_calculate_macd(self):
        """
        测试MACD计算
        """
        df = self.analyzer.calculate_macd(self.df)
        self.assertIn('MACD', df.columns)
        self.assertIn('MACD_signal', df.columns)
        self.assertIn('MACD_hist', df.columns)
    
    def test_calculate_kdj(self):
        """
        测试KDJ计算
        """
        df = self.analyzer.calculate_kdj(self.df)
        self.assertIn('K', df.columns)
        self.assertIn('D', df.columns)
        self.assertIn('J', df.columns)
    
    def test_calculate_rsi(self):
        """
        测试RSI计算
        """
        df = self.analyzer.calculate_rsi(self.df)
        self.assertIn('RSI', df.columns)
    
    def test_calculate_bollinger_bands(self):
        """
        测试布林带计算
        """
        df = self.analyzer.calculate_bollinger_bands(self.df)
        self.assertIn('BB_mid', df.columns)
        self.assertIn('BB_upper', df.columns)
        self.assertIn('BB_lower', df.columns)
    
    def test_calculate_all_indicators(self):
        """
        测试所有指标计算
        """
        df = self.analyzer.calculate_all_indicators(self.df)
        indicators = ['MA5', 'MA10', 'MA20', 'MACD', 'MACD_signal', 'MACD_hist',
                      'K', 'D', 'J', 'RSI', 'BB_mid', 'BB_upper', 'BB_lower']
        for indicator in indicators:
            self.assertIn(indicator, df.columns)

if __name__ == '__main__':
    unittest.main()
