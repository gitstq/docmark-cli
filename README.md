<!-- Language Switcher -->
<p align="center">
  <a href="#简体中文">简体中文</a> | 
  <a href="#繁體中文">繁體中文</a> | 
  <a href="#english">English</a>
</p>

---

<a name="简体中文"></a>
# 🦀 DocMark-CLI

<p align="center">
  <img src="https://img.shields.io/badge/version-1.0.0-blue.svg" alt="Version">
  <img src="https://img.shields.io/badge/python-3.8+-green.svg" alt="Python">
  <img src="https://img.shields.io/badge/license-MIT-orange.svg" alt="License">
  <img src="https://img.shields.io/badge/platform-cross--platform-lightgrey.svg" alt="Platform">
</p>

<p align="center">
  <strong>🚀 一款强大的文档转Markdown命令行工具</strong>
</p>

<p align="center">
  支持多种格式 • 批量处理 • 自定义模板 • 跨平台
</p>

---

## 🎉 项目介绍

**DocMark-CLI** 是一款专为开发者打造的文档转换利器，能够将各种常见文档格式快速转换为整洁、规范的Markdown文档。

### 💡 解决的痛点

- 📄 **格式混乱**：不同来源的文档格式各异，难以统一管理
- ⏰ **效率低下**：手动转换文档耗时耗力，容易出错
- 🔄 **批量困难**：大量文档需要逐个处理，效率极低
- 📝 **格式丢失**：转换后格式错乱，需要大量手动调整

### ✨ 自研差异化亮点

- 🎯 **零依赖核心**：核心功能无需额外安装复杂依赖
- ⚡ **极速转换**：优化的解析引擎，毫秒级响应
- 🔧 **高度可配置**：支持自定义模板、格式选项
- 📦 **批量处理**：递归目录处理，一键转换整个项目
- 🌐 **多格式支持**：HTML、JSON、YAML、TOML、CSV等主流格式

---

## ✨ 核心特性

### 📋 支持的格式

| 类别 | 格式 | 扩展名 |
|------|------|--------|
| 🌐 Web文档 | HTML | `.html`, `.htm`, `.xhtml` |
| 📊 数据格式 | JSON | `.json`, `.jsonc`, `.json5` |
| ⚙️ 配置文件 | YAML | `.yaml`, `.yml` |
| ⚙️ 配置文件 | TOML | `.toml` |
| 📈 表格数据 | CSV/TSV | `.csv`, `.tsv`, `.tab` |
| 📝 文本文件 | Text | `.txt`, `.text`, `.md` |

### 🔥 核心功能

- ✅ **智能格式检测**：自动识别文件格式，无需手动指定
- ✅ **批量目录处理**：递归扫描目录，批量转换所有支持的文件
- ✅ **自定义模板**：支持模板变量，灵活定制输出格式
- ✅ **表格优化**：智能识别CSV数据，生成规范的Markdown表格
- ✅ **代码高亮**：自动识别代码语言，添加语法高亮标记
- ✅ **链接保留**：可选择保留或移除HTML中的链接和图片
- ✅ **进度显示**：实时显示转换进度，支持彩色输出

---

## 🚀 快速开始

### 📋 环境要求

- Python 3.8 或更高版本
- pip 包管理器

### 📦 安装

```bash
# 使用 pip 安装
pip install docmark-cli

# 或从源码安装
git clone https://github.com/gitstq/docmark-cli.git
cd docmark-cli
pip install -e .
```

### 🔧 可选依赖

```bash
# 安装PDF支持
pip install docmark-cli[pdf]

# 安装OCR支持（图片文字识别）
pip install docmark-cli[ocr]

# 安装PPT支持
pip install docmark-cli[pptx]

# 安装所有可选功能
pip install docmark-cli[all]
```

### 💻 基本使用

```bash
# 查看帮助
docmark --help

# 转换单个文件
docmark convert document.html

# 转换并保存到指定文件
docmark convert data.json -o output.md

# 批量转换目录
docmark batch ./documents ./markdown --recursive

# 查看支持的格式
docmark formats

# 查看文件信息
docmark info document.html
```

---

## 📖 详细使用指南

### 🔄 单文件转换

```bash
# 基本转换（输出到终端）
docmark convert input.html

# 保存到文件
docmark convert input.html -o output.md

# 指定输入格式
docmark convert data.txt --format json

# 使用自定义模板
docmark convert input.html --template "# {filename}\n\n{content}"
```

### 📁 批量处理

```bash
# 转换目录下所有支持的文件
docmark batch ./input ./output

# 递归处理子目录
docmark batch ./input ./output --recursive

# 只处理特定格式
docmark batch ./input ./output -e html -e json -e yaml

# 使用模板
docmark batch ./input ./output --template "# {basename}\n\n{content}"
```

### ⚙️ 配置选项

#### HTML转换选项

```bash
# 保留链接（默认）
docmark convert page.html --preserve-links

# 不保留链接
docmark convert page.html --no-preserve-links

# 保留图片（默认）
docmark convert page.html --preserve-images

# 不保留图片
docmark convert page.html --no-preserve-images
```

#### CSV转换选项

```bash
# 指定分隔符
docmark convert data.csv --delimiter ";"

# 无表头模式
docmark convert data.csv --no-header
```

### 📝 模板变量

在模板中可以使用以下变量：

| 变量 | 说明 |
|------|------|
| `{content}` | 转换后的Markdown内容 |
| `{filename}` | 原始文件名（含扩展名） |
| `{basename}` | 文件名（不含扩展名） |
| `{extension}` | 文件扩展名 |

示例：

```bash
docmark convert input.html --template "## 来源: {filename}\n\n{content}\n\n---\n*由DocMark-CLI生成*"
```

---

## 💡 设计思路与迭代规划

### 🏗️ 技术架构

```
docmark-cli/
├── src/docmark/
│   ├── __init__.py      # 包入口
│   ├── cli.py           # 命令行接口
│   ├── converter.py     # 核心转换器
│   └── parsers/         # 格式解析器
│       ├── base.py      # 解析器基类
│       ├── html.py      # HTML解析器
│       ├── json_parser.py
│       ├── yaml_parser.py
│       ├── toml_parser.py
│       └── csv_parser.py
├── tests/               # 测试用例
├── pyproject.toml       # 项目配置
└── README.md            # 文档
```

### 🎯 技术选型

- **Click**: 强大的命令行框架，支持丰富的参数和子命令
- **Rich**: 美化终端输出，支持进度条、表格、颜色
- **BeautifulSoup4**: HTML/XML解析，处理复杂网页结构
- **标准库优先**: 尽量使用Python标准库，减少依赖

### 📅 迭代规划

#### v1.1.0（计划中）
- [ ] PDF文档支持
- [ ] Word文档（.docx）支持
- [ ] PowerPoint（.pptx）支持

#### v1.2.0（计划中）
- [ ] 图片OCR文字识别
- [ ] 自定义输出主题
- [ ] 配置文件支持

#### v2.0.0（未来）
- [ ] 插件系统
- [ ] 在线API服务
- [ ] GUI界面

---

## 📦 打包与部署指南

### 🔨 开发环境搭建

```bash
# 克隆仓库
git clone https://github.com/gitstq/docmark-cli.git
cd docmark-cli

# 创建虚拟环境
python -m venv venv
source venv/bin/activate  # Linux/macOS
# 或 venv\Scripts\activate  # Windows

# 安装开发依赖
pip install -e ".[dev]"
```

### 🧪 运行测试

```bash
# 运行所有测试
pytest

# 运行测试并生成覆盖率报告
pytest --cov=docmark --cov-report=html
```

### 📦 构建发布

```bash
# 安装构建工具
pip install build twine

# 构建包
python -m build

# 检查包
twine check dist/*

# 上传到PyPI
twine upload dist/*
```

---

## 🤝 贡献指南

我们欢迎所有形式的贡献！

### 📝 提交Issue

- 🐛 Bug报告：请提供复现步骤、错误信息、环境信息
- 💡 功能建议：请描述使用场景和预期效果
- 📚 文档改进：欢迎指出文档中的错误或不足

### 🔀 提交PR

1. Fork本仓库
2. 创建功能分支 (`git checkout -b feature/amazing-feature`)
3. 提交更改 (`git commit -m 'feat: 添加某某功能'`)
4. 推送分支 (`git push origin feature/amazing-feature`)
5. 创建Pull Request

### 📋 提交规范

使用 [Conventional Commits](https://www.conventionalcommits.org/) 规范：

- `feat:` 新功能
- `fix:` Bug修复
- `docs:` 文档更新
- `style:` 代码格式调整
- `refactor:` 代码重构
- `test:` 测试相关
- `chore:` 构建/工具相关

---

## 📄 开源协议说明

本项目采用 [MIT License](LICENSE) 开源协议。

### 📜 协议要点

- ✅ 商业使用
- ✅ 修改
- ✅ 分发
- ✅ 私人使用
- ❌ 责任
- ❌ 保证

---

<p align="center">
  Made with ❤️ by <a href="https://github.com/gitstq">SOLO Agent</a>
</p>

<p align="center">
  ⭐ 如果这个项目对你有帮助，请给一个Star支持一下！
</p>

---

<a name="繁體中文"></a>
# 🦀 DocMark-CLI

<p align="center">
  <img src="https://img.shields.io/badge/version-1.0.0-blue.svg" alt="Version">
  <img src="https://img.shields.io/badge/python-3.8+-green.svg" alt="Python">
  <img src="https://img.shields.io/badge/license-MIT-orange.svg" alt="License">
  <img src="https://img.shields.io/badge/platform-cross--platform-lightgrey.svg" alt="Platform">
</p>

<p align="center">
  <strong>🚀 一款強大的文件轉Markdown命令列工具</strong>
</p>

<p align="center">
  支援多種格式 • 批次處理 • 自訂範本 • 跨平台
</p>

---

## 🎉 專案介紹

**DocMark-CLI** 是一款專為開發者打造的文件轉換利器，能夠將各種常見文件格式快速轉換為整潔、規範的Markdown文件。

### 💡 解決的痛點

- 📄 **格式混亂**：不同來源的文件格式各異，難以統一管理
- ⏰ **效率低下**：手動轉換文件耗時耗力，容易出錯
- 🔄 **批次困難**：大量文件需要逐個處理，效率極低
- 📝 **格式遺失**：轉換後格式錯亂，需要大量手動調整

### ✨ 自研差異化亮點

- 🎯 **零依賴核心**：核心功能無需額外安裝複雜依賴
- ⚡ **極速轉換**：優化的解析引擎，毫秒級響應
- 🔧 **高度可配置**：支援自訂範本、格式選項
- 📦 **批次處理**：遞迴目錄處理，一鍵轉換整個專案
- 🌐 **多格式支援**：HTML、JSON、YAML、TOML、CSV等主流格式

---

## ✨ 核心特性

### 📋 支援的格式

| 類別 | 格式 | 副檔名 |
|------|------|--------|
| 🌐 網頁文件 | HTML | `.html`, `.htm`, `.xhtml` |
| 📊 資料格式 | JSON | `.json`, `.jsonc`, `.json5` |
| ⚙️ 設定檔 | YAML | `.yaml`, `.yml` |
| ⚙️ 設定檔 | TOML | `.toml` |
| 📈 表格資料 | CSV/TSV | `.csv`, `.tsv`, `.tab` |
| 📝 文字檔案 | Text | `.txt`, `.text`, `.md` |

### 🔥 核心功能

- ✅ **智慧格式偵測**：自動識別檔案格式，無需手動指定
- ✅ **批次目錄處理**：遞迴掃描目錄，批次轉換所有支援的檔案
- ✅ **自訂範本**：支援範本變數，靈活定製輸出格式
- ✅ **表格優化**：智慧識別CSV資料，生成規範的Markdown表格
- ✅ **程式碼高亮**：自動識別程式碼語言，添加語法高亮標記
- ✅ **連結保留**：可選擇保留或移除HTML中的連結和圖片
- ✅ **進度顯示**：即時顯示轉換進度，支援彩色輸出

---

## 🚀 快速開始

### 📋 環境要求

- Python 3.8 或更高版本
- pip 套件管理器

### 📦 安裝

```bash
# 使用 pip 安裝
pip install docmark-cli

# 或從原始碼安裝
git clone https://github.com/gitstq/docmark-cli.git
cd docmark-cli
pip install -e .
```

### 🔧 選用依賴

```bash
# 安裝PDF支援
pip install docmark-cli[pdf]

# 安裝OCR支援（圖片文字辨識）
pip install docmark-cli[ocr]

# 安裝PPT支援
pip install docmark-cli[pptx]

# 安裝所有選用功能
pip install docmark-cli[all]
```

### 💻 基本使用

```bash
# 查看說明
docmark --help

# 轉換單一檔案
docmark convert document.html

# 轉換並儲存到指定檔案
docmark convert data.json -o output.md

# 批次轉換目錄
docmark batch ./documents ./markdown --recursive

# 查看支援的格式
docmark formats

# 查看檔案資訊
docmark info document.html
```

---

## 📖 詳細使用指南

### 🔄 單一檔案轉換

```bash
# 基本轉換（輸出到終端）
docmark convert input.html

# 儲存到檔案
docmark convert input.html -o output.md

# 指定輸入格式
docmark convert data.txt --format json

# 使用自訂範本
docmark convert input.html --template "# {filename}\n\n{content}"
```

### 📁 批次處理

```bash
# 轉換目錄下所有支援的檔案
docmark batch ./input ./output

# 遞迴處理子目錄
docmark batch ./input ./output --recursive

# 只處理特定格式
docmark batch ./input ./output -e html -e json -e yaml

# 使用範本
docmark batch ./input ./output --template "# {basename}\n\n{content}"
```

### ⚙️ 配置選項

#### HTML轉換選項

```bash
# 保留連結（預設）
docmark convert page.html --preserve-links

# 不保留連結
docmark convert page.html --no-preserve-links

# 保留圖片（預設）
docmark convert page.html --preserve-images

# 不保留圖片
docmark convert page.html --no-preserve-images
```

#### CSV轉換選項

```bash
# 指定分隔符號
docmark convert data.csv --delimiter ";"

# 無標題列模式
docmark convert data.csv --no-header
```

---

## 💡 設計思路與迭代規劃

### 🏗️ 技術架構

```
docmark-cli/
├── src/docmark/
│   ├── __init__.py      # 套件入口
│   ├── cli.py           # 命令列介面
│   ├── converter.py     # 核心轉換器
│   └── parsers/         # 格式解析器
│       ├── base.py      # 解析器基底類別
│       ├── html.py      # HTML解析器
│       ├── json_parser.py
│       ├── yaml_parser.py
│       ├── toml_parser.py
│       └── csv_parser.py
├── tests/               # 測試案例
├── pyproject.toml       # 專案設定
└── README.md            # 說明文件
```

### 📅 迭代規劃

#### v1.1.0（計劃中）
- [ ] PDF文件支援
- [ ] Word文件（.docx）支援
- [ ] PowerPoint（.pptx）支援

#### v1.2.0（計劃中）
- [ ] 圖片OCR文字辨識
- [ ] 自訂輸出主題
- [ ] 設定檔支援

---

## 📦 打包與部署指南

### 🔨 開發環境搭建

```bash
# 複製儲存庫
git clone https://github.com/gitstq/docmark-cli.git
cd docmark-cli

# 建立虛擬環境
python -m venv venv
source venv/bin/activate  # Linux/macOS
# 或 venv\Scripts\activate  # Windows

# 安裝開發依賴
pip install -e ".[dev]"
```

### 🧪 執行測試

```bash
# 執行所有測試
pytest

# 執行測試並產生覆蓋率報告
pytest --cov=docmark --cov-report=html
```

---

## 🤝 貢獻指南

我們歡迎所有形式的貢獻！

### 📝 提交Issue

- 🐛 Bug報告：請提供重現步驟、錯誤訊息、環境資訊
- 💡 功能建議：請描述使用情境和預期效果
- 📚 文件改進：歡迎指出文件中的錯誤或不足

### 🔀 提交PR

1. Fork本儲存庫
2. 建立功能分支 (`git checkout -b feature/amazing-feature`)
3. 提交變更 (`git commit -m 'feat: 新增某某功能'`)
4. 推送分支 (`git push origin feature/amazing-feature`)
5. 建立Pull Request

---

## 📄 開源授權條款說明

本專案採用 [MIT License](LICENSE) 開源授權條款。

---

<p align="center">
  Made with ❤️ by <a href="https://github.com/gitstq">SOLO Agent</a>
</p>

<p align="center">
  ⭐ 如果這個專案對你有幫助，請給一個Star支持一下！
</p>

---

<a name="english"></a>
# 🦀 DocMark-CLI

<p align="center">
  <img src="https://img.shields.io/badge/version-1.0.0-blue.svg" alt="Version">
  <img src="https://img.shields.io/badge/python-3.8+-green.svg" alt="Python">
  <img src="https://img.shields.io/badge/license-MIT-orange.svg" alt="License">
  <img src="https://img.shields.io/badge/platform-cross--platform-lightgrey.svg" alt="Platform">
</p>

<p align="center">
  <strong>🚀 A Powerful CLI Tool for Converting Documents to Markdown</strong>
</p>

<p align="center">
  Multi-format Support • Batch Processing • Custom Templates • Cross-platform
</p>

---

## 🎉 Introduction

**DocMark-CLI** is a powerful document conversion tool designed for developers, capable of quickly converting various common document formats into clean, standardized Markdown documents.

### 💡 Problems Solved

- 📄 **Format Chaos**: Documents from different sources have various formats, making unified management difficult
- ⏰ **Low Efficiency**: Manual document conversion is time-consuming and error-prone
- 🔄 **Batch Difficulty**: Large numbers of documents need individual processing, extremely inefficient
- 📝 **Format Loss**: Converted documents have messy formatting requiring extensive manual adjustment

### ✨ Unique Features

- 🎯 **Zero-dependency Core**: Core functionality without complex dependencies
- ⚡ **Lightning Fast**: Optimized parsing engine with millisecond response
- 🔧 **Highly Configurable**: Custom templates and format options
- 📦 **Batch Processing**: Recursive directory processing, one-click project conversion
- 🌐 **Multi-format Support**: HTML, JSON, YAML, TOML, CSV and other mainstream formats

---

## ✨ Core Features

### 📋 Supported Formats

| Category | Format | Extensions |
|----------|--------|------------|
| 🌐 Web Documents | HTML | `.html`, `.htm`, `.xhtml` |
| 📊 Data Formats | JSON | `.json`, `.jsonc`, `.json5` |
| ⚙️ Config Files | YAML | `.yaml`, `.yml` |
| ⚙️ Config Files | TOML | `.toml` |
| 📈 Tabular Data | CSV/TSV | `.csv`, `.tsv`, `.tab` |
| 📝 Text Files | Text | `.txt`, `.text`, `.md` |

### 🔥 Key Features

- ✅ **Smart Format Detection**: Automatically identifies file format without manual specification
- ✅ **Batch Directory Processing**: Recursively scans directories, batch converts all supported files
- ✅ **Custom Templates**: Supports template variables for flexible output formatting
- ✅ **Table Optimization**: Intelligently identifies CSV data to generate proper Markdown tables
- ✅ **Code Highlighting**: Automatically detects code language and adds syntax highlighting markers
- ✅ **Link Preservation**: Option to preserve or remove links and images in HTML
- ✅ **Progress Display**: Real-time conversion progress with colorful output

---

## 🚀 Quick Start

### 📋 Requirements

- Python 3.8 or higher
- pip package manager

### 📦 Installation

```bash
# Install with pip
pip install docmark-cli

# Or install from source
git clone https://github.com/gitstq/docmark-cli.git
cd docmark-cli
pip install -e .
```

### 🔧 Optional Dependencies

```bash
# Install PDF support
pip install docmark-cli[pdf]

# Install OCR support (image text recognition)
pip install docmark-cli[ocr]

# Install PPT support
pip install docmark-cli[pptx]

# Install all optional features
pip install docmark-cli[all]
```

### 💻 Basic Usage

```bash
# Show help
docmark --help

# Convert a single file
docmark convert document.html

# Convert and save to specified file
docmark convert data.json -o output.md

# Batch convert directory
docmark batch ./documents ./markdown --recursive

# View supported formats
docmark formats

# View file information
docmark info document.html
```

---

## 📖 Detailed Usage Guide

### 🔄 Single File Conversion

```bash
# Basic conversion (output to terminal)
docmark convert input.html

# Save to file
docmark convert input.html -o output.md

# Specify input format
docmark convert data.txt --format json

# Use custom template
docmark convert input.html --template "# {filename}\n\n{content}"
```

### 📁 Batch Processing

```bash
# Convert all supported files in directory
docmark batch ./input ./output

# Recursively process subdirectories
docmark batch ./input ./output --recursive

# Process only specific formats
docmark batch ./input ./output -e html -e json -e yaml

# Use template
docmark batch ./input ./output --template "# {basename}\n\n{content}"
```

### ⚙️ Configuration Options

#### HTML Conversion Options

```bash
# Preserve links (default)
docmark convert page.html --preserve-links

# Don't preserve links
docmark convert page.html --no-preserve-links

# Preserve images (default)
docmark convert page.html --preserve-images

# Don't preserve images
docmark convert page.html --no-preserve-images
```

#### CSV Conversion Options

```bash
# Specify delimiter
docmark convert data.csv --delimiter ";"

# No header mode
docmark convert data.csv --no-header
```

### 📝 Template Variables

The following variables can be used in templates:

| Variable | Description |
|----------|-------------|
| `{content}` | Converted Markdown content |
| `{filename}` | Original filename (with extension) |
| `{basename}` | Filename (without extension) |
| `{extension}` | File extension |

Example:

```bash
docmark convert input.html --template "## Source: {filename}\n\n{content}\n\n---\n*Generated by DocMark-CLI*"
```

---

## 💡 Design Philosophy & Roadmap

### 🏗️ Technical Architecture

```
docmark-cli/
├── src/docmark/
│   ├── __init__.py      # Package entry
│   ├── cli.py           # CLI interface
│   ├── converter.py     # Core converter
│   └── parsers/         # Format parsers
│       ├── base.py      # Base parser class
│       ├── html.py      # HTML parser
│       ├── json_parser.py
│       ├── yaml_parser.py
│       ├── toml_parser.py
│       └── csv_parser.py
├── tests/               # Test cases
├── pyproject.toml       # Project config
└── README.md            # Documentation
```

### 🎯 Technology Choices

- **Click**: Powerful CLI framework with rich parameters and subcommands
- **Rich**: Beautiful terminal output with progress bars, tables, colors
- **BeautifulSoup4**: HTML/XML parsing for complex web structures
- **Stdlib First**: Prioritize Python standard library to minimize dependencies

### 📅 Roadmap

#### v1.1.0 (Planned)
- [ ] PDF document support
- [ ] Word document (.docx) support
- [ ] PowerPoint (.pptx) support

#### v1.2.0 (Planned)
- [ ] Image OCR text recognition
- [ ] Custom output themes
- [ ] Configuration file support

#### v2.0.0 (Future)
- [ ] Plugin system
- [ ] Online API service
- [ ] GUI interface

---

## 📦 Build & Deployment

### 🔨 Development Setup

```bash
# Clone repository
git clone https://github.com/gitstq/docmark-cli.git
cd docmark-cli

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Linux/macOS
# or venv\Scripts\activate  # Windows

# Install development dependencies
pip install -e ".[dev]"
```

### 🧪 Running Tests

```bash
# Run all tests
pytest

# Run tests with coverage report
pytest --cov=docmark --cov-report=html
```

### 📦 Build & Publish

```bash
# Install build tools
pip install build twine

# Build package
python -m build

# Check package
twine check dist/*

# Upload to PyPI
twine upload dist/*
```

---

## 🤝 Contributing

We welcome all forms of contributions!

### 📝 Submitting Issues

- 🐛 Bug reports: Please provide reproduction steps, error messages, environment info
- 💡 Feature suggestions: Please describe use cases and expected outcomes
- 📚 Documentation improvements: Welcome to point out errors or deficiencies

### 🔀 Submitting PRs

1. Fork this repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'feat: add some feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Create a Pull Request

### 📋 Commit Convention

Use [Conventional Commits](https://www.conventionalcommits.org/) specification:

- `feat:` New feature
- `fix:` Bug fix
- `docs:` Documentation update
- `style:` Code formatting
- `refactor:` Code refactoring
- `test:` Testing
- `chore:` Build/tooling

---

## 📄 License

This project is licensed under the [MIT License](LICENSE).

### 📜 License Summary

- ✅ Commercial use
- ✅ Modification
- ✅ Distribution
- ✅ Private use
- ❌ Liability
- ❌ Warranty

---

<p align="center">
  Made with ❤️ by <a href="https://github.com/gitstq">SOLO Agent</a>
</p>

<p align="center">
  ⭐ If this project helps you, please give it a Star!
</p>
