import pandas as pd
import numpy as np
from .config import TECHNICAL_INDICATORS

class TechnicalAnalyzer:
    """
    技术分析器，负责计算各种技术指标
    """
    
    def __init__(self):
        pass
    
    def calculate_ma(self, df, periods=None):
        """
        计算移动平均线
        
        Args:
            df: 股票数据DataFrame
            periods: 周期列表，默认使用配置中的值
            
        Returns:
            pd.DataFrame: 包含移动平均线的DataFrame
        """
        if periods is None:
            periods = TECHNICAL_INDICATORS['ma']
        
        for period in periods:
            df[f'MA{period}'] = df['close'].rolling(window=period).mean()
        
        return df
    
    def calculate_macd(self, df, fast=None, slow=None, signal=None):
        """
        计算MACD指标
        
        Args:
            df: 股票数据DataFrame
            fast: 快线周期
            slow: 慢线周期
            signal: 信号周期
            
        Returns:
            pd.DataFrame: 包含MACD指标的DataFrame
        """
        if fast is None:
            fast = TECHNICAL_INDICATORS['macd']['fast']
        if slow is None:
            slow = TECHNICAL_INDICATORS['macd']['slow']
        if signal is None:
            signal = TECHNICAL_INDICATORS['macd']['signal']
        
        # 计算EMA
        ema_fast = df['close'].ewm(span=fast, adjust=False).mean()
        ema_slow = df['close'].ewm(span=slow, adjust=False).mean()
        
        # 计算MACD线
        df['MACD'] = ema_fast - ema_slow
        
        # 计算信号线
        df['MACD_signal'] = df['MACD'].ewm(span=signal, adjust=False).mean()
        
        # 计算柱状图
        df['MACD_hist'] = df['MACD'] - df['MACD_signal']
        
        return df
    
    def calculate_kdj(self, df, n=None, m1=None, m2=None):
        """
        计算KDJ指标
        
        Args:
            df: 股票数据DataFrame
            n: 周期
            m1: K线周期
            m2: D线周期
            
        Returns:
            pd.DataFrame: 包含KDJ指标的DataFrame
        """
        if n is None:
            n = TECHNICAL_INDICATORS['kdj']['n']
        if m1 is None:
            m1 = TECHNICAL_INDICATORS['kdj']['m1']
        if m2 is None:
            m2 = TECHNICAL_INDICATORS['kdj']['m2']
        
        # 计算RSV
        df['low_n'] = df['low'].rolling(window=n).min()
        df['high_n'] = df['high'].rolling(window=n).max()
        df['RSV'] = (df['close'] - df['low_n']) / (df['high_n'] - df['low_n']) * 100
        
        # 计算K、D、J值
        df['K'] = df['RSV'].ewm(alpha=1/m1, adjust=False).mean()
        df['D'] = df['K'].ewm(alpha=1/m2, adjust=False).mean()
        df['J'] = 3 * df['K'] - 2 * df['D']
        
        # 清理临时列
        df.drop(['low_n', 'high_n', 'RSV'], axis=1, inplace=True)
        
        return df
    
    def calculate_rsi(self, df, period=None):
        """
        计算RSI指标
        
        Args:
            df: 股票数据DataFrame
            period: 周期
            
        Returns:
            pd.DataFrame: 包含RSI指标的DataFrame
        """
        if period is None:
            period = TECHNICAL_INDICATORS['rsi']
        
        # 计算价格变化
        delta = df['close'].diff()
        
        # 计算上涨和下跌
        gain = delta.where(delta > 0, 0)
        loss = -delta.where(delta < 0, 0)
        
        # 计算平均上涨和下跌
        avg_gain = gain.rolling(window=period).mean()
        avg_loss = loss.rolling(window=period).mean()
        
        # 计算RSI
        rs = avg_gain / avg_loss
        df['RSI'] = 100 - (100 / (1 + rs))
        
        return df
    
    def calculate_bollinger_bands(self, df, period=None, num_std=2):
        """
        计算布林带
        
        Args:
            df: 股票数据DataFrame
            period: 周期
            num_std: 标准差倍数
            
        Returns:
            pd.DataFrame: 包含布林带的DataFrame
        """
        if period is None:
            period = TECHNICAL_INDICATORS['bollinger']
        
        # 计算中轨
        df['BB_mid'] = df['close'].rolling(window=period).mean()
        
        # 计算标准差
        df['BB_std'] = df['close'].rolling(window=period).std()
        
        # 计算上轨和下轨
        df['BB_upper'] = df['BB_mid'] + num_std * df['BB_std']
        df['BB_lower'] = df['BB_mid'] - num_std * df['BB_std']
        
        return df
    
    def calculate_all_indicators(self, df):
        """
        计算所有技术指标
        
        Args:
            df: 股票数据DataFrame
            
        Returns:
            pd.DataFrame: 包含所有技术指标的DataFrame
        """
        df = self.calculate_ma(df)
        df = self.calculate_macd(df)
        df = self.calculate_kdj(df)
        df = self.calculate_rsi(df)
        df = self.calculate_bollinger_bands(df)
        
        return df
