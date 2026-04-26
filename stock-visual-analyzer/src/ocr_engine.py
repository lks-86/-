import pytesseract
from PIL import Image
import re
from .config import TESSERACT_PATH, OCR_LANGUAGE

# 设置tesseract路径
pytesseract.pytesseract.tesseract_cmd = TESSERACT_PATH

class OCREngine:
    """
    OCR引擎，负责识别截图中的文本
    """
    
    def __init__(self):
        pass
    
    def recognize_text(self, image_path):
        """
        识别图片中的文本
        
        Args:
            image_path: 图片路径
            
        Returns:
            str: 识别的文本
        """
        # 打开图片
        image = Image.open(image_path)
        
        # 识别文本
        text = pytesseract.image_to_string(image, lang=OCR_LANGUAGE)
        
        return text
    
    def clean_text(self, text):
        """
        清洗OCR识别结果
        
        Args:
            text: 原始识别文本
            
        Returns:
            str: 清洗后的文本
        """
        # 移除多余空白字符
        text = re.sub(r'\s+', ' ', text)
        
        # 替换常见OCR错误
        replacements = {
            'O': '0',
            'o': '0',
            'l': '1',
            'I': '1',
            'B': '8',
            'S': '5',
            'Z': '2',
            'z': '2'
        }
        
        for old, new in replacements.items():
            text = text.replace(old, new)
        
        return text
    
    def extract_stock_info(self, text):
        """
        从识别文本中提取股票信息
        
        Args:
            text: 清洗后的文本
            
        Returns:
            dict: 股票信息
        """
        stock_info = {}
        
        # 提取股票代码和名称
        code_match = re.search(r'(\d{6})\s*([\u4e00-\u9fa5]+)', text)
        if code_match:
            stock_info['code'] = code_match.group(1)
            stock_info['name'] = code_match.group(2)
        
        # 提取价格信息
        price_match = re.search(r'([\d.]+)', text)
        if price_match:
            stock_info['price'] = price_match.group(1)
        
        # 提取涨跌信息
        change_match = re.search(r'([+-]?[\d.]+)%?', text)
        if change_match:
            stock_info['change'] = change_match.group(1)
        
        # 提取成交量
        volume_match = re.search(r'([\d.]+)[亿万千]*', text)
        if volume_match:
            stock_info['volume'] = volume_match.group(1)
        
        return stock_info
