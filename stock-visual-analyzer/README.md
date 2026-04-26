# 股票视觉分析助手

## 项目介绍

股票视觉分析助手是一个基于纯视觉方案的股票数据采集和分析工具。通过MuMu模拟器运行同花顺APP，使用Python对模拟器窗口进行截图，然后通过OCR识别股票数据，最后进行技术分析并生成可视化图表。

## 核心功能

- **数据采集**：通过截图获取同花顺APP上的股票数据
- **OCR识别**：使用pytesseract识别截图中的文本数据
- **数据结构化**：将OCR结果转换为结构化数据
- **技术分析**：计算MA、MACD、KDJ、RSI、布林带等技术指标
- **可视化**：绘制K线图、指标图和成交量图
- **报告生成**：保存分析报告为Excel和图片

## 技术栈

- Python 3.10+
- 截图：pyautogui
- OCR：pytesseract（带中文包）、Pillow
- 数据处理：pandas、numpy
- 技术指标：自定义实现
- 可视化：matplotlib、mplfinance
- 模拟器：MuMu模拟器

## 安装步骤

### 1. 安装Python

确保安装了Python 3.10或更高版本。

### 2. 安装依赖

```bash
pip install -r requirements.txt
```

### 3. 安装Tesseract OCR

1. 下载Tesseract OCR安装包：[https://github.com/UB-Mannheim/tesseract/wiki](https://github.com/UB-Mannheim/tesseract/wiki)
2. 安装时选择中文语言包
3. 将Tesseract安装路径添加到系统环境变量，或在`src/config.py`中修改`TESSERACT_PATH`配置

### 4. 安装MuMu模拟器

1. 下载并安装MuMu模拟器：[https://mumu.163.com/](https://mumu.163.com/)
2. 在模拟器中安装同花顺APP
3. 启动同花顺APP并登录

### 5. 配置窗口坐标

1. 运行MuMu模拟器，调整窗口大小为540x960
2. 记录模拟器窗口的左上角坐标
3. 在`src/config.py`中修改`MUMU_WINDOW`配置

## 使用方法

### 1. 启动程序

```bash
python main.py
```

### 2. 命令行菜单

- **1. 采集数据**：对模拟器窗口进行截图并解析
- **2. 分析数据**：计算技术指标
- **3. 可视化数据**：绘制K线图和指标图
- **4. 保存报告**：保存分析报告为Excel
- **5. 一键完成**：执行采集→分析→可视化→保存的完整流程
- **0. 退出**：退出程序

### 3. 操作流程

1. 打开MuMu模拟器，进入同花顺APP的个股行情页
2. 运行程序，选择"一键完成"或逐步执行操作
3. 查看生成的分析报告和图表

## 项目结构

```
stock-visual-analyzer/
├── src/                # 核心代码
│   ├── screenshot.py   # 截图模块
│   ├── ocr_engine.py   # OCR识别模块
│   ├── data_parser.py  # 数据解析模块
│   ├── analysis.py     # 技术分析模块
│   ├── visualize.py    # 可视化模块
│   └── config.py       # 配置文件
├── data/               # 数据存储目录
├── tests/              # 测试文件
├── main.py             # 入口文件
├── requirements.txt    # 依赖文件
├── README.md           # 项目文档
└── .gitignore          # Git忽略文件
```

## 注意事项

1. 确保MuMu模拟器窗口位置和大小与`config.py`中的配置一致
2. 确保Tesseract OCR已正确安装并配置了中文语言包
3. 同花顺APP界面应保持清晰，避免遮挡
4. 首次运行可能需要调整OCR识别参数以提高准确率
5. 本项目仅用于学习和研究，请勿用于商业用途

## 故障排除

- **OCR识别不准确**：调整截图区域或Tesseract配置
- **截图失败**：检查模拟器窗口坐标是否正确
- **依赖安装失败**：使用pip的国内镜像源
- **图表生成失败**：确保matplotlib和mplfinance版本兼容

## 许可证

MIT License
