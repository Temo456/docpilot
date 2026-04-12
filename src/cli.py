"""
DocPilot 命令行入口
"""

import click
from pathlib import Path
import sys
import os

# 设置 UTF-8 编码
os.environ['PYTHONIOENCODING'] = 'utf-8'

# 添加 src 到路径
sys.path.insert(0, str(Path(__file__).parent))

from core.formatter import DocumentFormatter, format_document
from core.converter import DocumentConverter, convert_document
from core.batch import BatchProcessor, batch_format
from core.template import TemplateManager, BUILTIN_TEMPLATES


@click.group()
@click.version_option(version="0.1.0", prog_name="DocPilot")
def cli():
    """DocPilot - AI 驱动的智能文档排版助手"""
    pass


@cli.command()
@click.argument('input_path', type=click.Path(exists=True))
@click.option('-o', '--output', 'output_path', type=click.Path(),
              help='输出文件路径 (默认覆盖原文件)')
@click.option('-t', '--template', 'template_name', default='default',
              type=click.Choice(list(BUILTIN_TEMPLATES.keys())),
              help='使用指定模板')
@click.option('-b', '--batch', is_flag=True,
              help='批量处理模式')
@click.option('-r', '--recursive', is_flag=True,
              help='递归处理子目录 (仅批量模式)')
def format(input_path, output_path, template_name, batch, recursive):
    """排版文档"""
    
    if batch:
        # 批量模式
        output_dir = output_path or Path(input_path).parent / "formatted"
        results = batch_format(input_path, str(output_dir), template_name)
        click.echo(f"成功处理 {len(results)} 个文件")
    else:
        # 单个文件模式
        try:
            result = format_document(input_path, output_path, template_name)
            click.echo(f"排版完成：{result}")
        except Exception as e:
            click.echo(f"排版失败：{e}", err=True)
            sys.exit(1)


@cli.command()
@click.argument('input_path', type=click.Path(exists=True))
@click.option('-o', '--output', 'output_path', type=click.Path(), required=True,
              help='输出文件路径')
@click.option('--template', 'template_path', type=click.Path(exists=True),
              help='Word 参考模板路径')
def convert(input_path, output_path, template_path):
    """转换文档格式"""
    
    try:
        converter = DocumentConverter()
        
        # 根据扩展名判断转换类型
        input_ext = Path(input_path).suffix.lower()
        output_ext = Path(output_path).suffix.lower()
        
        extra_args = []
        if template_path:
            extra_args = ['--reference-doc', template_path]
        
        result = converter.convert(input_path, output_path, extra_args)
        click.echo(f"转换完成：{result}")
        
    except Exception as e:
        click.echo(f"转换失败：{e}", err=True)
        sys.exit(1)


@cli.command()
@click.option('-l', '--list-only', is_flag=True,
              help='仅列出可用模板')
@click.option('-n', '--name', 'template_name',
              help='查看指定模板详情')
def templates(list_only, template_name):
    """管理模板"""
    
    manager = TemplateManager()
    
    if list_only:
        click.echo("可用模板:")
        for name in manager.list_templates():
            click.echo(f"  - {name}")
    elif template_name:
        template = manager.get_template(template_name)
        if template:
            click.echo(f"\n模板：{template.get('name', template_name)}")
            click.echo(f"描述：{template.get('description', '无')}")
            click.echo(f"分类：{template.get('category', 'general')}")
        else:
            click.echo(f"模板不存在：{template_name}")
    else:
        click.echo("可用模板:")
        for name, config in BUILTIN_TEMPLATES.items():
            click.echo(f"\n  {name}")
            click.echo(f"    名称：{config['name']}")
            click.echo(f"    描述：{config['description']}")


@cli.command()
@click.argument('input_path', type=click.Path(exists=True), required=False)
@click.option('-o', '--output', 'output_path', type=click.Path(),
              help='输出文件路径')
def gui(input_path, output_path):
    """启动图形界面"""
    
    try:
        from gui import DocPilotGUI
        app = DocPilotGUI(input_path if input_path else None)
        app.run()
    except ImportError as e:
        click.echo(f"无法启动 GUI: {e}")
        click.echo("请安装 PyQt6: pip install PyQt6")
        sys.exit(1)


def main():
    """主入口"""
    cli()


if __name__ == '__main__':
    main()
