"""
文档格式转换器

支持 Word/PDF/Markdown/HTML 等格式互转
"""

import subprocess
from pathlib import Path
from typing import Optional
import shutil


class DocumentConverter:
    """文档转换器"""
    
    def __init__(self):
        """初始化转换器"""
        self.pandoc_path = self._find_pandoc()
    
    def _find_pandoc(self) -> Optional[str]:
        """查找 pandoc 可执行文件"""
        # 尝试在系统 PATH 中查找
        pandoc = shutil.which("pandoc")
        if pandoc:
            return pandoc
        
        # 常见安装路径
        possible_paths = [
            r"C:\Program Files\Pandoc\pandoc.exe",
            r"C:\Program Files (x86)\Pandoc\pandoc.exe",
        ]
        
        for path in possible_paths:
            if Path(path).exists():
                return path
        
        return None
    
    def convert(self, input_path: str, output_path: str, 
                extra_args: Optional[list] = None) -> str:
        """
        转换文档格式
        
        Args:
            input_path: 输入文件路径
            output_path: 输出文件路径
            extra_args: 额外参数
            
        Returns:
            输出文件路径
        """
        if not self.pandoc_path:
            raise RuntimeError(
                "未找到 pandoc，请先安装：https://pandoc.org/installing.html"
            )
        
        input_path = Path(input_path)
        output_path = Path(output_path)
        
        if not input_path.exists():
            raise FileNotFoundError(f"文件不存在：{input_path}")
        
        # 构建命令
        cmd = [self.pandoc_path, str(input_path), "-o", str(output_path)]
        
        if extra_args:
            cmd.extend(extra_args)
        
        # 执行转换
        try:
            result = subprocess.run(
                cmd,
                check=True,
                capture_output=True,
                text=True,
                timeout=300  # 5 分钟超时
            )
        except subprocess.CalledProcessError as e:
            raise RuntimeError(f"转换失败：{e.stderr}")
        except subprocess.TimeoutExpired:
            raise RuntimeError("转换超时，文件可能过大")
        
        return str(output_path)
    
    def pdf_to_word(self, input_path: str, output_path: Optional[str] = None) -> str:
        """PDF 转 Word"""
        input_path = Path(input_path)
        
        if not output_path:
            output_path = input_path.with_suffix(".docx")
        
        # PDF 转 Word 需要特殊处理
        # 这里使用 PyMuPDF 作为备选方案
        try:
            import fitz  # PyMuPDF
            return self._pdf_to_word_mupdf(input_path, output_path)
        except ImportError:
            raise RuntimeError("需要安装 PyMuPDF: pip install PyMuPDF")
    
    def _pdf_to_word_mupdf(self, input_path: Path, output_path: Path) -> str:
        """使用 PyMuPDF 转换 PDF 到 Word"""
        import fitz
        from docx import Document
        
        # 打开 PDF
        pdf = fitz.open(input_path)
        
        # 创建 Word 文档
        doc = Document()
        
        # 逐页转换
        for page_num in range(len(pdf)):
            page = pdf[page_num]
            text = page.get_text()
            
            # 添加页面标记
            doc.add_paragraph(f"--- 第 {page_num + 1} 页 ---")
            doc.add_paragraph(text)
        
        # 保存
        doc.save(output_path)
        pdf.close()
        
        return str(output_path)
    
    def markdown_to_word(self, input_path: str, output_path: Optional[str] = None,
                         template: Optional[str] = None) -> str:
        """Markdown 转 Word"""
        input_path = Path(input_path)
        
        if not output_path:
            output_path = input_path.with_suffix(".docx")
        
        extra_args = []
        
        # 使用参考文档模板
        if template:
            extra_args.extend(["--reference-doc", template])
        
        return self.convert(input_path, output_path, extra_args)
    
    def word_to_markdown(self, input_path: str, output_path: Optional[str] = None) -> str:
        """Word 转 Markdown"""
        input_path = Path(input_path)
        
        if not output_path:
            output_path = input_path.with_suffix(".md")
        
        return self.convert(input_path, output_path)
    
    def html_to_word(self, input_path: str, output_path: Optional[str] = None) -> str:
        """HTML 转 Word"""
        input_path = Path(input_path)
        
        if not output_path:
            output_path = input_path.with_suffix(".docx")
        
        return self.convert(input_path, output_path)
    
    def clean_web_content(self, text: str) -> str:
        """
        清洁网页复制内容
        
        Args:
            text: 从网页复制的文本
            
        Returns:
            清洁后的文本
        """
        from bs4 import BeautifulSoup
        
        # 解析 HTML
        soup = BeautifulSoup(text, 'html.parser')
        
        # 移除脚本和样式
        for tag in soup(['script', 'style']):
            tag.decompose()
        
        # 获取纯文本
        text = soup.get_text()
        
        # 清理空白行
        lines = [line.strip() for line in text.splitlines()]
        lines = [line for line in lines if line]
        
        return '\n\n'.join(lines)


def convert_document(input_path: str, output_path: str, **kwargs) -> str:
    """
    便捷函数：转换文档格式
    
    Args:
        input_path: 输入文件路径
        output_path: 输出文件路径
        **kwargs: 额外参数
        
    Returns:
        输出文件路径
    """
    converter = DocumentConverter()
    return converter.convert(input_path, output_path, **kwargs)
