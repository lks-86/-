import os
import sys
import pandas as pd
from src.screenshot import ScreenshotManager
from src.data_parser import DataParser
from src.analysis import TechnicalAnalyzer
from src.visualize import Visualizer

class StockVisualAnalyzer:
    """
    股票视觉分析助手主类
    """
    
    def __init__(self):
        self.screenshot_manager = ScreenshotManager()
        self.data_parser = DataParser()
        self.analyzer = TechnicalAnalyzer()
        self.visualizer = Visualizer()
    
    def capture_data(self):
        """
        采集数据：截图并解析
        """
        print("开始采集数据...")
        
        # 捕获所有区域
        screenshots = self.screenshot_manager.capture_all_regions()
        
        # 解析价格区域
        if 'price' in screenshots:
            stock_info = self.data_parser.parse_from_screenshot(screenshots['price'])
            print("解析结果:")
            print(stock_info)
            
            return stock_info
        else:
            print("无法捕获价格区域")
            return None
    
    def analyze_data(self, stock_info):
        """
        分析数据：计算技术指标
        """
        if stock_info is None or stock_info.empty:
            print("没有数据可分析")
            return None
        
        print("开始分析数据...")
        
        # 获取股票代码和名称
        code = stock_info['code'].iloc[0] if 'code' in stock_info.columns else '600000'
        name = stock_info['name'].iloc[0] if 'name' in stock_info.columns else '浦发银行'
        
        # 创建示例数据（实际项目中应从截图中提取更多数据）
        df = self.data_parser.create_sample_data(code, name)
        
        # 计算技术指标
        df = self.analyzer.calculate_all_indicators(df)
        
        print("技术指标计算完成")
        print(df.tail())
        
        return df
    
    def visualize_data(self, df):
        """
        可视化数据：绘制K线图和指标图
        """
        if df is None or df.empty:
            print("没有数据可可视化")
            return
        
        print("开始可视化数据...")
        
        # 获取股票名称
        name = df['name'].iloc[0] if 'name' in df.columns else '股票'
        code = df['code'].iloc[0] if 'code' in df.columns else ''
        title = f"{name} ({code})"
        
        # 绘制K线图
        self.visualizer.plot_kline(df, title)
        
        # 绘制指标图
        self.visualizer.plot_indicators(df, title)
        
        print("可视化完成")
    
    def save_report(self, stock_info, df):
        """
        保存分析报告
        """
        if stock_info is None and df is None:
            print("没有数据可保存")
            return
        
        print("保存分析报告...")
        
        # 生成文件名
        timestamp = pd.Timestamp.now().strftime('%Y%m%d_%H%M%S')
        filename = f"report_{timestamp}.xlsx"
        filepath = os.path.join('data', filename)
        
        # 创建Excel写入器
        with pd.ExcelWriter(filepath, engine='openpyxl') as writer:
            # 写入股票基本信息
            if stock_info is not None:
                stock_info.to_excel(writer, sheet_name='基本信息', index=False)
            
            # 写入详细数据
            if df is not None:
                df.to_excel(writer, sheet_name='详细数据')
        
        print(f"报告已保存到: {filepath}")
    
    def run(self):
        """
        运行主菜单
        """
        while True:
            print("\n股票视觉分析助手")
            print("1. 采集数据")
            print("2. 分析数据")
            print("3. 可视化数据")
            print("4. 保存报告")
            print("5. 一键完成（采集→分析→可视化→保存）")
            print("0. 退出")
            
            choice = input("请选择操作: ")
            
            if choice == '1':
                stock_info = self.capture_data()
            elif choice == '2':
                # 假设已经采集了数据
                stock_info = getattr(self, 'stock_info', None)
                df = self.analyze_data(stock_info)
                setattr(self, 'df', df)
            elif choice == '3':
                df = getattr(self, 'df', None)
                self.visualize_data(df)
            elif choice == '4':
                stock_info = getattr(self, 'stock_info', None)
                df = getattr(self, 'df', None)
                self.save_report(stock_info, df)
            elif choice == '5':
                # 一键完成
                stock_info = self.capture_data()
                setattr(self, 'stock_info', stock_info)
                
                df = self.analyze_data(stock_info)
                setattr(self, 'df', df)
                
                self.visualize_data(df)
                self.save_report(stock_info, df)
                
                print("\n一键完成！")
            elif choice == '0':
                print("退出程序...")
                break
            else:
                print("无效选择，请重新输入")

if __name__ == "__main__":
    analyzer = StockVisualAnalyzer()
    analyzer.run()
