"""
DocPilot 测试用例
"""

import pytest
from pathlib import Path
import sys

# 添加 src 到路径
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from core.formatter import DocumentFormatter, format_document


class TestDocumentFormatter:
    """测试文档排版器"""
    
    def test_init(self):
        """测试初始化"""
        formatter = DocumentFormatter()
        assert formatter is not None
        assert formatter.template_name == "default"
    
    def test_init_with_template(self):
        """测试使用模板初始化"""
        formatter = DocumentFormatter("business_report")
        assert formatter.template_name == "business_report"
    
    def test_format_nonexistent_file(self):
        """测试处理不存在的文件"""
        formatter = DocumentFormatter()
        with pytest.raises(FileNotFoundError):
            formatter.format("nonexistent.docx")
    
    def test_format_document(self, tmp_path):
        """测试排版文档"""
        # 创建测试文档
        from docx import Document
        doc = Document()
        doc.add_heading("测试标题", 0)
        doc.add_paragraph("这是一个测试段落。")
        
        input_path = tmp_path / "test_input.docx"
        output_path = tmp_path / "test_output.docx"
        
        doc.save(input_path)
        
        # 排版
        result = format_document(str(input_path), str(output_path))
        
        # 验证
        assert Path(result).exists()
        assert result == str(output_path)
    
    def test_builtin_templates(self):
        """测试内置模板"""
        templates = ["default", "business_report", "academic_paper"]
        
        for template in templates:
            formatter = DocumentFormatter(template)
            assert formatter.styles is not None


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
