# 配置文件

# MuMu模拟器窗口坐标（需要根据实际情况调整）
MUMU_WINDOW = {
    'left': 100,    # 窗口左上角x坐标
    'top': 100,     # 窗口左上角y坐标
    'width': 540,   # 窗口宽度
    'height': 960   # 窗口高度
}

# 截图区域配置（相对于模拟器窗口的坐标）
SCREEN_REGIONS = {
    # 股票价格区域
    'price': {
        'left': 50,
        'top': 150,
        'width': 440,
        'height': 200
    },
    # K线图区域
    'kline': {
        'left': 20,
        'top': 350,
        'width': 500,
        'height': 400
    },
    # 成交量区域
    'volume': {
        'left': 20,
        'top': 750,
        'width': 500,
        'height': 150
    }
}

# 数据存储路径
DATA_DIR = 'data'

# OCR配置
TESSERACT_PATH = r'C:\Program Files\Tesseract-OCR\tesseract.exe'  # tesseract安装路径
OCR_LANGUAGE = 'chi_sim'  # 中文识别

# 技术指标配置
TECHNICAL_INDICATORS = {
    'ma': [5, 10, 20],  # 移动平均线周期
    'macd': {'fast': 12, 'slow': 26, 'signal': 9},  # MACD参数
    'kdj': {'n': 9, 'm1': 3, 'm2': 3},  # KDJ参数
    'rsi': 14,  # RSI周期
    'bollinger': 20  # 布林带周期
}

# 图表配置
CHART_CONFIG = {
    'figsize': (12, 10),  # 图表大小
    'dpi': 100,  # 图表分辨率
    'style': 'yahoo'  # mplfinance图表风格
}
