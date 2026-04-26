import matplotlib.pyplot as plt
import mplfinance as mpf
import os
from .config import CHART_CONFIG, DATA_DIR

class Visualizer:
    """
    可视化器，负责绘制K线图和技术指标
    """
    
    def __init__(self):
        # 确保数据目录存在
        os.makedirs(DATA_DIR, exist_ok=True)
    
    def plot_kline(self, df, title=None):
        """
        绘制K线图
        
        Args:
            df: 股票数据DataFrame，需要包含open, high, low, close, volume列
            title: 图表标题
            
        Returns:
            str: 图表保存路径
        """
        # 设置图表大小
        fig = plt.figure(figsize=CHART_CONFIG['figsize'], dpi=CHART_CONFIG['dpi'])
        
        # 创建子图
        ax1 = plt.subplot(3, 1, 1)
        ax2 = plt.subplot(3, 1, 2, sharex=ax1)
        ax3 = plt.subplot(3, 1, 3, sharex=ax1)
        
        # 绘制K线图
        mpf.plot(
            df,
            type='candle',
            ax=ax1,
            volume=ax3,
            style=CHART_CONFIG['style'],
            title=title,
            show_nontrading=False
        )
        
        # 绘制MACD
        if 'MACD' in df.columns and 'MACD_signal' in df.columns and 'MACD_hist' in df.columns:
            ax2.plot(df.index, df['MACD'], label='MACD', color='blue')
            ax2.plot(df.index, df['MACD_signal'], label='Signal', color='red')
            ax2.bar(df.index, df['MACD_hist'], label='Histogram', color='green')
            ax2.legend()
            ax2.set_ylabel('MACD')
        
        # 绘制其他指标
        if 'RSI' in df.columns:
            ax4 = ax2.twinx()
            ax4.plot(df.index, df['RSI'], label='RSI', color='purple')
            ax4.axhline(70, color='red', linestyle='--')
            ax4.axhline(30, color='green', linestyle='--')
            ax4.set_ylabel('RSI')
            ax4.legend(loc='upper right')
        
        # 调整布局
        plt.tight_layout()
        
        # 生成文件名
        if title:
            filename = f"{title.replace(' ', '_')}_kline.png"
        else:
            filename = "kline_chart.png"
        filepath = os.path.join(DATA_DIR, filename)
        
        # 保存图表
        plt.savefig(filepath)
        plt.close()
        print(f"图表已保存到: {filepath}")
        
        return filepath
    
    def plot_indicators(self, df, title=None):
        """
        绘制技术指标图
        
        Args:
            df: 股票数据DataFrame，包含技术指标
            title: 图表标题
            
        Returns:
            str: 图表保存路径
        """
        # 设置图表大小
        fig = plt.figure(figsize=CHART_CONFIG['figsize'], dpi=CHART_CONFIG['dpi'])
        
        # 创建子图
        ax1 = plt.subplot(3, 1, 1)
        ax2 = plt.subplot(3, 1, 2, sharex=ax1)
        ax3 = plt.subplot(3, 1, 3, sharex=ax1)
        
        # 绘制价格和移动平均线
        ax1.plot(df.index, df['close'], label='Close', color='blue')
        for col in df.columns:
            if col.startswith('MA'):
                ax1.plot(df.index, df[col], label=col)
        ax1.legend()
        ax1.set_ylabel('Price')
        
        # 绘制KDJ
        if 'K' in df.columns and 'D' in df.columns and 'J' in df.columns:
            ax2.plot(df.index, df['K'], label='K', color='blue')
            ax2.plot(df.index, df['D'], label='D', color='red')
            ax2.plot(df.index, df['J'], label='J', color='green')
            ax2.axhline(80, color='red', linestyle='--')
            ax2.axhline(20, color='green', linestyle='--')
            ax2.legend()
            ax2.set_ylabel('KDJ')
        
        # 绘制布林带
        if 'BB_upper' in df.columns and 'BB_mid' in df.columns and 'BB_lower' in df.columns:
            ax3.plot(df.index, df['close'], label='Close', color='blue')
            ax3.plot(df.index, df['BB_upper'], label='Upper', color='red', linestyle='--')
            ax3.plot(df.index, df['BB_mid'], label='Mid', color='green', linestyle='--')
            ax3.plot(df.index, df['BB_lower'], label='Lower', color='purple', linestyle='--')
            ax3.fill_between(df.index, df['BB_lower'], df['BB_upper'], alpha=0.1, color='gray')
            ax3.legend()
            ax3.set_ylabel('Bollinger Bands')
        
        # 设置标题
        if title:
            plt.suptitle(title)
        
        # 调整布局
        plt.tight_layout()
        
        # 生成文件名
        if title:
            filename = f"{title.replace(' ', '_')}_indicators.png"
        else:
            filename = "indicators_chart.png"
        filepath = os.path.join(DATA_DIR, filename)
        
        # 保存图表
        plt.savefig(filepath)
        plt.close()
        print(f"指标图已保存到: {filepath}")
        
        return filepath
