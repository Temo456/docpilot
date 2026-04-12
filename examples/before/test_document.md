# 测试文档 - 排版前

这是一份测试文档，用于演示 DocPilot 的排版功能。

## 第一章 项目介绍

这个项目很好，有很多功能。首先它很实用，能帮你自动排版文档。其次它很简单，一键就能使用。最后它很快速，处理速度超快。

### 1.1 功能列表

1. 自动识别标题
2. 统一字体字号
3. 调整段落间距
4. 生成目录
5. 批量处理

### 1.2 使用场景

办公人员：处理各种报告、会议纪要
学生：排版论文、作业
律师：整理合同、法律文档
行政：统一公司文档格式

## 第二章 技术原理

### 2.1 核心算法

DocPilot 使用先进的 NLP 技术识别文档结构。通过正则表达式匹配标题模式。利用 python-docx 库操作 Word 文档。

### 2.2 支持的格式

Word (.docx, .doc)
PDF (.pdf)
Markdown (.md)
HTML (.html)

## 第三章 使用教程

### 3.1 安装方法

pip install docpilot

或者下载安装包直接安装。

### 3.2 基本用法

命令行模式:
docpilot format input.docx -o output.docx

图形界面模式:
docpilot gui

### 3.3 高级功能

批量处理:
docpilot format ./documents/ -o ./formatted/ --batch

使用模板:
docpilot format input.docx --template business_report

## 总结

DocPilot 是一个强大的文档排版工具。它能帮你节省大量时间。让文档排版变得简单高效。快来试试吧！
