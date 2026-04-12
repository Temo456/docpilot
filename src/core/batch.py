"""
批量处理器

支持批量处理多个文档
"""

from pathlib import Path
from typing import List, Optional, Callable
from concurrent.futures import ThreadPoolExecutor, as_completed
import tqdm


class BatchProcessor:
    """批量处理器"""
    
    def __init__(self, max_workers: int = 4):
        """
        初始化批量处理器
        
        Args:
            max_workers: 最大并发数
        """
        self.max_workers = max_workers
        self.results = []
        self.errors = []
    
    def process_files(self, 
                     input_pattern: str,
                     output_dir: str,
                     process_func: Callable,
                     recursive: bool = False) -> List[str]:
        """
        批量处理文件
        
        Args:
            input_pattern: 输入文件模式 (如 *.docx)
            output_dir: 输出目录
            process_func: 处理函数
            recursive: 是否递归子目录
            
        Returns:
            处理后的文件路径列表
        """
        input_path = Path(input_pattern)
        output_path = Path(output_dir)
        
        # 创建输出目录
        output_path.mkdir(parents=True, exist_ok=True)
        
        # 收集文件
        if input_path.is_dir():
            if recursive:
                files = list(input_path.rglob("*"))
            else:
                files = list(input_path.glob("*"))
        else:
            # 支持通配符
            parent = input_path.parent
            pattern = input_path.name
            files = list(parent.glob(pattern))
        
        # 过滤文件 (只处理文档)
        valid_extensions = {'.docx', '.doc', '.pdf', '.md', '.txt'}
        files = [f for f in files if f.suffix.lower() in valid_extensions]
        
        if not files:
            print(f"未找到符合条件的文件：{input_pattern}")
            return []
        
        print(f"找到 {len(files)} 个文件，开始处理...")
        
        # 批量处理
        self.results = []
        self.errors = []
        
        with ThreadPoolExecutor(max_workers=self.max_workers) as executor:
            # 提交任务
            future_to_file = {
                executor.submit(self._process_single, f, output_path, process_func): f
                for f in files
            }
            
            # 处理结果
            with tqdm.tqdm(total=len(files), desc="处理进度") as pbar:
                for future in as_completed(future_to_file):
                    file_path = future_to_file[future]
                    try:
                        result = future.result()
                        if result:
                            self.results.append(result)
                    except Exception as e:
                        error_msg = f"{file_path}: {str(e)}"
                        self.errors.append(error_msg)
                        print(f"\n❌ 处理失败：{error_msg}")
                    finally:
                        pbar.update(1)
        
        # 打印统计
        print(f"\n✅ 处理完成!")
        print(f"   成功：{len(self.results)} 个")
        print(f"   失败：{len(self.errors)} 个")
        
        if self.errors:
            print(f"\n错误详情:")
            for error in self.errors[:5]:  # 只显示前 5 个错误
                print(f"  - {error}")
            if len(self.errors) > 5:
                print(f"  ... 还有 {len(self.errors) - 5} 个错误")
        
        return self.results
    
    def _process_single(self, file_path: Path, output_dir: Path, 
                       process_func: Callable) -> Optional[str]:
        """
        处理单个文件
        
        Args:
            file_path: 文件路径
            output_dir: 输出目录
            process_func: 处理函数
            
        Returns:
            输出文件路径
        """
        try:
            # 确定输出路径
            output_path = output_dir / file_path.name
            
            # 执行处理
            result = process_func(str(file_path), str(output_path))
            
            return result
            
        except Exception as e:
            raise e
    
    def merge_documents(self, file_paths: List[str], output_path: str,
                       add_page_break: bool = True) -> str:
        """
        合并多个文档
        
        Args:
            file_paths: 文件路径列表
            output_path: 输出路径
            add_page_break: 是否在文档间添加分页符
            
        Returns:
            输出文件路径
        """
        from docx import Document
        from docx.enum.text import WD_BREAK
        
        output_path = Path(output_path)
        
        # 创建新文档
        merged_doc = Document()
        
        for i, file_path in enumerate(file_paths):
            file_path = Path(file_path)
            
            if not file_path.exists():
                print(f"警告：文件不存在，跳过 - {file_path}")
                continue
            
            # 加载文档
            doc = Document(file_path)
            
            # 添加文件名作为标题 (可选)
            if i > 0:
                merged_doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)
            
            merged_doc.add_heading(file_path.name, level=1)
            
            # 复制内容
            for element in doc.element.body:
                merged_doc.element.body.append(element)
        
        # 保存
        merged_doc.save(output_path)
        
        return str(output_path)
    
    def add_watermark(self, file_paths: List[str], watermark_text: str,
                     output_dir: str) -> List[str]:
        """
        批量添加水印
        
        Args:
            file_paths: 文件路径列表
            watermark_text: 水印文字
            output_dir: 输出目录
            
        Returns:
            输出文件路径列表
        """
        # TODO: 实现水印功能
        print("水印功能开发中...")
        return []
    
    def add_headers_footers(self, file_paths: List[str],
                           header_text: Optional[str] = None,
                           footer_text: Optional[str] = None,
                           output_dir: Optional[str] = None) -> List[str]:
        """
        批量添加页眉页脚
        
        Args:
            file_paths: 文件路径列表
            header_text: 页眉文字
            footer_text: 页脚文字
            output_dir: 输出目录
            
        Returns:
            输出文件路径列表
        """
        from docx import Document
        from docx.shared import Pt
        
        output_path = Path(output_dir) if output_dir else None
        results = []
        
        for file_path in file_paths:
            file_path = Path(file_path)
            
            if not file_path.exists():
                continue
            
            # 加载文档
            doc = Document(file_path)
            
            # 设置页眉
            if header_text:
                section = doc.sections[0]
                header = section.header
                header_para = header.paragraphs[0] if header.paragraphs else header.add_paragraph()
                header_para.text = header_text
                
                for run in header_para.runs:
                    run.font.size = Pt(9)
            
            # 设置页脚
            if footer_text:
                section = doc.sections[0]
                footer = section.footer
                footer_para = footer.paragraphs[0] if footer.paragraphs else footer.add_paragraph()
                footer_para.text = footer_text
                
                for run in footer_para.runs:
                    run.font.size = Pt(9)
            
            # 保存
            if output_path:
                out_file = output_path / file_path.name
            else:
                out_file = file_path
            
            doc.save(out_file)
            results.append(str(out_file))
        
        return results


def batch_format(input_pattern: str, output_dir: str, 
                template: str = "default") -> List[str]:
    """
    便捷函数：批量排版文档
    
    Args:
        input_pattern: 输入文件模式
        output_dir: 输出目录
        template: 模板名称
        
    Returns:
        处理后的文件路径列表
    """
    from .formatter import DocumentFormatter
    
    processor = BatchProcessor()
    formatter = DocumentFormatter(template)
    
    return processor.process_files(
        input_pattern,
        output_dir,
        formatter.format
    )
