"""
文档排版核心引擎

使用 python-docx 处理 Word 文档，实现智能排版功能
"""

from docx import Document
from docx.shared import Pt, Cm, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.enum.style import WD_STYLE_TYPE
from docx.oxml.ns import qn
import re
from pathlib import Path
from typing import Optional, List, Dict


class DocumentFormatter:
    """文档排版器"""
    
    def __init__(self, template_name: str = "default"):
        """
        初始化排版器
        
        Args:
            template_name: 模板名称
        """
        self.template_name = template_name
        self.styles = self._load_template(template_name)
        
    def _load_template(self, name: str) -> Dict:
        """加载模板配置"""
        templates = {
            "default": {
                "font_name": "宋体",
                "font_size": 12,  # 小四
                "line_spacing": 1.5,
                "paragraph_spacing_before": 0,
                "paragraph_spacing_after": 0,
                "first_line_indent": 2,  # 首行缩进 2 字符
                "heading1_size": 16,  # 三号
                "heading2_size": 14,  # 四号
                "heading3_size": 12,  # 小四
            },
            "business_report": {
                "font_name": "微软雅黑",
                "font_size": 11,
                "line_spacing": 1.5,
                "paragraph_spacing_before": 6,
                "paragraph_spacing_after": 0,
                "first_line_indent": 0,
                "heading1_size": 18,
                "heading2_size": 14,
                "heading3_size": 12,
            },
            "academic_paper": {
                "font_name": "宋体",
                "font_size": 12,
                "line_spacing": 1.25,
                "paragraph_spacing_before": 0,
                "paragraph_spacing_after": 0,
                "first_line_indent": 2,
                "heading1_size": 14,
                "heading2_size": 13,
                "heading3_size": 12,
            },
        }
        return templates.get(name, templates["default"])
    
    def format(self, input_path: str, output_path: Optional[str] = None) -> str:
        """
        排版文档
        
        Args:
            input_path: 输入文件路径
            output_path: 输出文件路径 (可选，默认覆盖原文件)
            
        Returns:
            输出文件路径
        """
        input_path = Path(input_path)
        
        if not input_path.exists():
            raise FileNotFoundError(f"文件不存在：{input_path}")
        
        # 确定输出路径
        if output_path:
            output_path = Path(output_path)
        else:
            output_path = input_path
        
        # 加载文档
        doc = Document(input_path)
        
        # 应用排版
        self._format_document(doc)
        
        # 保存
        doc.save(output_path)
        
        return str(output_path)
    
    def _format_document(self, doc: Document) -> None:
        """应用排版到文档"""
        
        # 设置默认字体
        self._set_default_font(doc)
        
        # 识别并格式化标题
        self._format_headings(doc)
        
        # 格式化段落
        self._format_paragraphs(doc)
        
        # 格式化列表
        self._format_lists(doc)
        
        # 格式化表格
        self._format_tables(doc)
        
        # 添加目录 (如果文档超过 5 页)
        if len(doc.paragraphs) > 100:
            self._add_table_of_contents(doc)
    
    def _set_default_font(self, doc: Document) -> None:
        """设置默认字体"""
        style = doc.styles['Normal']
        font = style.font
        font.name = self.styles["font_name"]
        font.size = Pt(self.styles["font_size"])
        
        # 设置中文字体
        style.element.rPr.rFonts.set(qn('w:eastAsia'), self.styles["font_name"])
    
    def _format_headings(self, doc: Document) -> None:
        """识别并格式化标题"""
        
        heading_patterns = [
            (r'^第 [一二三四五六七八九十]+[章编部分] ', 1),  # 第一章
            (r'^第 [一二三四五六七八九十]+[节条] ', 2),  # 第一节
            (r'^[一二三四五六七八九十]+[、. ]', 1),  # 一、
            (r'^[(（]?[一二三四五六七八九十]+[)）]', 2),  # (一)
            (r'^[1-9][0-9]*[. .]', 2),  # 1.
            (r'^[(（]?[1-9][0-9]*[)）]', 3),  # (1)
        ]
        
        for para in doc.paragraphs:
            text = para.text.strip()
            
            for pattern, level in heading_patterns:
                if re.match(pattern, text):
                    self._apply_heading_style(para, doc, level)
                    break
    
    def _apply_heading_style(self, para, doc: Document, level: int) -> None:
        """应用标题样式"""
        style_name = f'Heading {level}'
        
        if style_name in doc.styles:
            para.style = style_name
        
        # 设置字体大小
        font = para.runs[0].font if para.runs else para.style.font
        if level == 1:
            font.size = Pt(self.styles["heading1_size"])
        elif level == 2:
            font.size = Pt(self.styles["heading2_size"])
        else:
            font.size = Pt(self.styles["heading3_size"])
        
        # 加粗
        font.bold = True
        
        # 段前段后间距
        para_format = para.paragraph_format
        para_format.space_before = Pt(12)
        para_format.space_after = Pt(6)
    
    def _format_paragraphs(self, doc: Document) -> None:
        """格式化段落"""
        
        for para in doc.paragraphs:
            # 跳过标题
            if para.style.name.startswith('Heading'):
                continue
            
            # 设置行距
            para_format = para.paragraph_format
            para_format.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
            
            # 设置段间距
            para_format.space_before = Pt(self.styles["paragraph_spacing_before"])
            para_format.space_after = Pt(self.styles["paragraph_spacing_after"])
            
            # 首行缩进
            if self.styles["first_line_indent"] > 0:
                para_format.first_line_indent = Cm(self.styles["first_line_indent"])
            
            # 设置字体
            for run in para.runs:
                run.font.name = self.styles["font_name"]
                run.font.size = Pt(self.styles["font_size"])
                run.element.rPr.rFonts.set(qn('w:eastAsia'), self.styles["font_name"])
    
    def _format_lists(self, doc: Document) -> None:
        """格式化列表"""
        # TODO: 实现列表格式化
        pass
    
    def _format_tables(self, doc: Document) -> None:
        """格式化表格"""
        
        for table in doc.tables:
            # 设置表格样式
            table.style = 'Table Grid'
            
            # 设置单元格字体
            for row in table.rows:
                for cell in row.cells:
                    for para in cell.paragraphs:
                        for run in para.runs:
                            run.font.name = self.styles["font_name"]
                            run.font.size = Pt(self.styles["font_size"])
                            run.element.rPr.rFonts.set(qn('w:eastAsia'), self.styles["font_name"])
    
    def _add_table_of_contents(self, doc: Document) -> None:
        """添加目录"""
        # TODO: 实现目录生成
        pass


def format_document(input_path: str, output_path: Optional[str] = None, 
                   template: str = "default") -> str:
    """
    便捷函数：排版文档
    
    Args:
        input_path: 输入文件路径
        output_path: 输出文件路径
        template: 模板名称
        
    Returns:
        输出文件路径
    """
    formatter = DocumentFormatter(template)
    return formatter.format(input_path, output_path)
