# DocPilot 📄✨

> 🚀 **AI 驱动的智能文档排版助手** - 一键把杂乱文档变成专业格式

[![Stars](https://img.shields.io/github/stars/yourname/DocPilot?style=flat-square)](https://github.com/yourname/DocPilot)
[![License](https://img.shields.io/badge/license-MIT-blue.svg?style=flat-square)](https://github.com/yourname/DocPilot/blob/main/LICENSE)
[![Python](https://img.shields.io/badge/python-3.8+-blue.svg?style=flat-square)](https://www.python.org/downloads/)
[![Downloads](https://img.shields.io/github/downloads/yourname/DocPilot/total?style=flat-square)](https://github.com/yourname/DocPilot/releases)

---

## 🎯 解决什么痛点？

你是否遇到过这些情况：

- ❌ 从网上复制的内容格式乱七八糟，调整半天还是乱
- ❌ Word 文档的标题/段落样式不统一，一个个手动调整累死人
- ❌ PDF 转 Word 后排版全乱，根本没法用
- ❌ 老板要求批量处理 100+ 文档，格式要统一，直接崩溃
- ❌ 在线工具不敢用，怕泄露公司文档和机密

**DocPilot 帮你一键解决！** 🎉

---

## ✨ 核心功能

### 1️⃣ 一键智能排版

AI 自动识别文档结构，统一字体、字号、行距、段间距，让文档瞬间变专业！

![Before/After 对比](./assets/demo-comparison.png)

### 2️⃣ 格式转换不乱版

支持 Word ↔ PDF ↔ Markdown ↔ HTML 互转，完美保留原排版

### 3️⃣ 内置专业模板

- 📊 商务报告
- 📝 会议纪要
- 📜 合同协议
- 🎓 学术论文
- 📋 产品说明书

### 4️⃣ 批量处理

一次处理 100+ 文档，统一格式规范，效率提升 10 倍！

### 5️⃣ 完全本地运行

🔒 文档不离本地，保护隐私安全，公司机密文件也能放心用

### 6️⃣ 中文优化

专为中文排版习惯设计，自动处理段落缩进、标点符号、标题层级

---

## 🚀 快速开始

### 方式一：下载安装包（推荐）

访问 [Releases 页面](https://github.com/yourname/DocPilot/releases) 下载对应系统的安装包：

- Windows: `DocPilot-Setup.exe`
- macOS: `DocPilot.dmg`
- Linux: `DocPilot.AppImage`

### 方式二：命令行安装

```bash
# 安装
pip install docpilot

# 验证安装
docpilot --version
```

### 使用方式

#### 🖥️ 图形界面模式

```bash
docpilot gui
```

打开图形界面，拖拽文档即可自动排版！

#### 💻 命令行模式

```bash
# 排版单个文档
docpilot format input.docx -o output.docx

# 使用指定模板
docpilot format input.docx -o output.docx --template business_report

# 批量处理整个文件夹
docpilot format ./documents/ -o ./formatted/ --batch

# 格式转换
docpilot convert input.pdf -o output.docx

# 查看帮助
docpilot --help
```

---

## 📊 效果对比

| 功能 | Word 自带 | Pandoc | 在线工具 | **DocPilot** |
|------|----------|--------|----------|--------------|
| 智能排版 | ❌ | ❌ | ⚠️ | ✅ |
| 批量处理 | ❌ | ⚠️ | ❌ | ✅ |
| 中文优化 | ⚠️ | ❌ | ⚠️ | ✅ |
| 本地运行 | ✅ | ✅ | ❌ | ✅ |
| 免费开源 | ❌ | ✅ | ❌ | ✅ |
| 图形界面 | ✅ | ❌ | ✅ | ✅ |
| AI 增强 | ❌ | ❌ | ⚠️ | ✅ |

---

## 🛠️ 技术栈

- **后端**: Python 3.8+
  - `python-docx` - Word 文档处理
  - `PyMuPDF` - PDF 处理
  - `pandoc` - 格式转换引擎
  - `transformers` - AI 文本分析
- **前端**: PyQt6 (跨平台桌面 GUI)
- **打包**: PyInstaller + Inno Setup

---

## 📝 实际案例

### 案例 1：会议纪要整理

**排版前：**
```
2024 年 1 月 15 日会议记录
参加人员：张三 李四 王五
会议内容：
1. 项目进度汇报张三说完成了 50%
2. 下一步计划李四说要做测试
3. 问题讨论有人说有 bug
```

**排版后：**
```
# 2024 年 1 月 15 日会议记录

## 参会人员
- 张三
- 李四
- 王五

## 会议内容

### 1. 项目进度汇报
张三表示项目已完成 50%。

### 2. 下一步计划
李四提出需要进行系统测试。

### 3. 问题讨论
与会人员反馈存在部分 Bug 需要修复。
```

### 案例 2：批量处理合同文档

某公司法务使用 DocPilot 批量处理 150+ 份合同文档：
- 统一字体 (宋体小四)
- 统一行距 (1.5 倍)
- 添加公司标准页眉页脚
- 自动生成目录

**耗时：从 3 天 → 10 分钟** ⚡

---

## 📦 项目结构

```
DocPilot/
├── src/                    # 源代码
│   ├── core/              # 核心排版引擎
│   ├── ai/                # AI 智能模块
│   └── gui.py             # 图形界面
├── templates/             # 内置模板
├── tests/                 # 测试用例
└── examples/              # 示例文档
```

---

## 🤝 贡献指南

欢迎贡献代码、提交 Issue、提出建议！

### 开发环境搭建

```bash
# 克隆项目
git clone https://github.com/yourname/DocPilot.git
cd DocPilot

# 安装依赖
pip install -r requirements.txt

# 运行测试
pytest tests/

# 启动开发模式
python src/gui.py
```

### 提交 PR

1. Fork 本项目
2. 创建特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 提交 Pull Request

---

## 📄 许可证

MIT License - 详见 [LICENSE](LICENSE) 文件

---

## 🙏 致谢

感谢以下开源项目：

- [python-docx](https://github.com/python-openxml/python-docx)
- [PyMuPDF](https://github.com/pymupdf/PyMuPDF)
- [Pandoc](https://github.com/jgm/pandoc)
- [HuggingFace Transformers](https://github.com/huggingface/transformers)

---

## 📬 联系方式

- 项目 Issues: [GitHub Issues](https://github.com/yourname/DocPilot/issues)
- 作者邮箱：your.email@example.com
- 技术交流群：[扫码加入](./assets/qr-code.png)

---

## 🌟 Star History

[![Star History Chart](https://api.star-history.com/svg?repos=yourname/DocPilot&type=Date)](https://star-history.com/#yourname/DocPilot&Date)

---

**Made with ❤️ by DocPilot Team**
