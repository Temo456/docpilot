"""
测试排版功能
"""

from docx import Document
from src.core.formatter import DocumentFormatter
import sys

# 创建一个测试文档
print("创建测试文档...")
doc = Document()

# 添加标题
doc.add_heading('第一章 项目介绍', 0)

# 添加段落
doc.add_paragraph('这是一个测试段落，用于演示排版功能。')
doc.add_paragraph('这是第二个段落，测试段间距效果。')

# 添加二级标题
doc.add_heading('1.1 功能列表', level=2)

# 添加列表
for i in range(1, 6):
    doc.add_paragraph(f'功能点 {i}', style='List Bullet')

# 添加表格
doc.add_heading('1.2 数据表格', level=2)
table = doc.add_table(rows=3, cols=3)
for i in range(3):
    for j in range(3):
        cell = table.cell(i, j)
        cell.text = f'单元格 {i+1},{j+1}'

# 保存测试文档
test_file = 'test_before.docx'
doc.save(test_file)
print(f"测试文档已保存：{test_file}")

# 使用排版器排版
print("\n开始排版...")
formatter = DocumentFormatter(template_name='business_report')
output_file = 'test_after.docx'

try:
    result = formatter.format(test_file, output_file)
    print(f"排版成功！输出文件：{result}")
    print("\n完成！请打开 test_after.docx 查看效果")
except Exception as e:
    print(f"排版失败：{e}")
    import traceback
    traceback.print_exc()
