# DocPilot 快速入门指南

欢迎使用 DocPilot！这是一个 AI 驱动的智能文档排版助手。

## 🚀 5 分钟快速上手

### 步骤 1: 安装依赖

```bash
cd DocPilot
pip install -r requirements.txt
```

**必需依赖:**
- python-docx (Word 处理)
- PyQt6 (图形界面)
- click (命令行)

**可选依赖:**
- PyMuPDF (PDF 处理)
- pandoc (格式转换)

### 步骤 2: 使用命令行

```bash
# 排版单个文档
python -m src.cli format examples/before/test_document.md -o output.docx

# 使用模板
python -m src.cli format examples/before/test_document.md -o output.docx -t business_report

# 批量处理
python -m src.cli format examples/before/ -o formatted/ -b

# 查看可用模板
python -m src.cli templates -l
```

### 步骤 3: 使用图形界面

```bash
# 启动 GUI
python -m src.cli gui

# 或直接运行
python src/gui.py
```

### 步骤 4: 测试

```bash
# 运行测试
pytest tests/
```

## 📋 内置模板

- **default** - 默认模板 (宋体小四，1.5 倍行距)
- **business_report** - 商务报告 (微软雅黑，段前间距)
- **meeting_notes** - 会议纪要
- **contract** - 合同协议 (仿宋字体)
- **academic_paper** - 学术论文 (1.25 倍行距)

## 💡 使用技巧

### 1. 批量处理文档

```bash
# 处理整个文件夹
docpilot format ./documents/ -o ./formatted/ --batch

# 递归处理子文件夹
docpilot format ./documents/ -o ./formatted/ --batch --recursive
```

### 2. 自定义模板

在 `templates/` 目录下创建新模板:

```bash
templates/
└── my_template/
    ├── config.json      # 模板配置
    └── reference.docx   # 参考文档 (可选)
```

### 3. 格式转换

```bash
# PDF 转 Word
docpilot convert input.pdf -o output.docx

# Markdown 转 Word
docpilot convert input.md -o output.docx

# Word 转 Markdown
docpilot convert input.docx -o output.md
```

## ❓ 常见问题

### Q: 提示找不到 pandoc?
A: pandoc 是独立工具，需要单独安装:
- Windows: 下载安装包 https://pandoc.org/installing.html
- macOS: `brew install pandoc`
- Linux: `sudo apt-get install pandoc`

### Q: 中文显示为乱码？
A: 确保系统安装了中文字体:
- Windows: 默认已安装
- macOS: 安装宋体/黑体
- Linux: `sudo apt-get install fonts-wqy-zenhei`

### Q: 批量处理速度慢？
A: 可以调整并发数:
```python
# 在 batch.py 中修改
processor = BatchProcessor(max_workers=8)  # 增加并发数
```

## 🎯 下一步

- 查看完整文档：README.md
- 查看示例：examples/
- 提交问题：GitHub Issues
- 贡献代码：CONTRIBUTING.md

祝你使用愉快！🎉
