import pyautogui
import os
from datetime import datetime
from .config import MUMU_WINDOW, SCREEN_REGIONS, DATA_DIR

class ScreenshotManager:
    """
    截图管理器，负责对MuMu模拟器窗口进行截图
    """
    
    def __init__(self):
        # 确保数据目录存在
        os.makedirs(DATA_DIR, exist_ok=True)
    
    def capture_window(self, region_name=None):
        """
        捕获模拟器窗口或指定区域的截图
        
        Args:
            region_name: 区域名称，如'price', 'kline', 'volume'，None表示整个窗口
            
        Returns:
            str: 截图保存路径
        """
        # 计算截图区域
        if region_name and region_name in SCREEN_REGIONS:
            region = SCREEN_REGIONS[region_name]
            left = MUMU_WINDOW['left'] + region['left']
            top = MUMU_WINDOW['top'] + region['top']
            width = region['width']
            height = region['height']
        else:
            # 整个窗口
            left = MUMU_WINDOW['left']
            top = MUMU_WINDOW['top']
            width = MUMU_WINDOW['width']
            height = MUMU_WINDOW['height']
        
        # 截图
        screenshot = pyautogui.screenshot(region=(left, top, width, height))
        
        # 生成文件名
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        filename = f"{timestamp}_{region_name or 'full'}.png"
        filepath = os.path.join(DATA_DIR, filename)
        
        # 保存截图
        screenshot.save(filepath)
        print(f"截图已保存到: {filepath}")
        
        return filepath
    
    def capture_all_regions(self):
        """
        捕获所有配置的区域
        
        Returns:
            dict: 区域名称到截图路径的映射
        """
        screenshots = {}
        for region_name in SCREEN_REGIONS:
            screenshots[region_name] = self.capture_window(region_name)
        return screenshots
