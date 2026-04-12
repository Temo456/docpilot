"""
模板管理器

管理和应用文档模板
"""

import json
from pathlib import Path
from typing import Dict, List, Optional
import shutil


class TemplateManager:
    """模板管理器"""
    
    def __init__(self, template_dir: Optional[str] = None):
        """
        初始化模板管理器
        
        Args:
            template_dir: 模板目录路径
        """
        if template_dir:
            self.template_dir = Path(template_dir)
        else:
            # 默认使用包内模板目录
            self.template_dir = Path(__file__).parent.parent.parent / "templates"
        
        self.templates = self._scan_templates()
    
    def _scan_templates(self) -> Dict[str, Dict]:
        """扫描可用模板"""
        templates = {}
        
        if not self.template_dir.exists():
            return templates
        
        for template_path in self.template_dir.iterdir():
            if template_path.is_dir():
                config_file = template_path / "config.json"
                if config_file.exists():
                    with open(config_file, 'r', encoding='utf-8') as f:
                        config = json.load(f)
                        templates[template_path.name] = config
        
        return templates
    
    def list_templates(self) -> List[str]:
        """列出所有可用模板"""
        return list(self.templates.keys())
    
    def get_template(self, name: str) -> Optional[Dict]:
        """
        获取模板配置
        
        Args:
            name: 模板名称
            
        Returns:
            模板配置字典
        """
        return self.templates.get(name)
    
    def get_template_path(self, name: str) -> Optional[Path]:
        """
        获取模板文件路径
        
        Args:
            name: 模板名称
            
        Returns:
            模板路径
        """
        template_path = self.template_dir / name
        if template_path.exists():
            return template_path
        return None
    
    def create_template(self, name: str, config: Dict, 
                       reference_doc: Optional[str] = None) -> Path:
        """
        创建新模板
        
        Args:
            name: 模板名称
            config: 模板配置
            reference_doc: 参考文档路径 (可选)
            
        Returns:
            模板目录路径
        """
        template_dir = self.template_dir / name
        template_dir.mkdir(parents=True, exist_ok=True)
        
        # 保存配置
        config_file = template_dir / "config.json"
        with open(config_file, 'w', encoding='utf-8') as f:
            json.dump(config, f, ensure_ascii=False, indent=2)
        
        # 复制参考文档
        if reference_doc:
            ref_path = Path(reference_doc)
            if ref_path.exists():
                shutil.copy(ref_path, template_dir / "reference.docx")
        
        # 更新模板列表
        self.templates[name] = config
        
        return template_dir
    
    def delete_template(self, name: str) -> bool:
        """
        删除模板
        
        Args:
            name: 模板名称
            
        Returns:
            是否成功删除
        """
        if name not in self.templates:
            return False
        
        template_path = self.template_dir / name
        if template_path.exists():
            shutil.rmtree(template_path)
            del self.templates[name]
            return True
        
        return False
    
    def export_template(self, name: str, output_path: str) -> str:
        """
        导出模板
        
        Args:
            name: 模板名称
            output_path: 输出路径 (zip 文件)
            
        Returns:
            输出文件路径
        """
        import zipfile
        
        template_path = self.get_template_path(name)
        if not template_path:
            raise FileNotFoundError(f"模板不存在：{name}")
        
        output_path = Path(output_path)
        
        with zipfile.ZipFile(output_path, 'w', zipfile.ZIP_DEFLATED) as zipf:
            for file_path in template_path.rglob('*'):
                if file_path.is_file():
                    arcname = file_path.relative_to(self.template_dir)
                    zipf.write(file_path, arcname)
        
        return str(output_path)
    
    def import_template(self, zip_path: str) -> str:
        """
        导入模板
        
        Args:
            zip_path: 模板压缩包路径
            
        Returns:
            模板名称
        """
        import zipfile
        
        zip_path = Path(zip_path)
        if not zip_path.exists():
            raise FileNotFoundError(f"文件不存在：{zip_path}")
        
        # 解压到模板目录
        with zipfile.ZipFile(zip_path, 'r') as zipf:
            zipf.extractall(self.template_dir)
        
        # 重新扫描模板
        self.templates = self._scan_templates()
        
        # 返回第一个模板名称
        return list(self.templates.keys())[-1] if self.templates else ""


# 内置模板配置
BUILTIN_TEMPLATES = {
    "default": {
        "name": "默认模板",
        "description": "通用文档排版模板",
        "category": "general",
        "settings": {
            "font_name": "宋体",
            "font_size": 12,
            "line_spacing": 1.5,
        }
    },
    "business_report": {
        "name": "商务报告",
        "description": "适用于商务报告、方案文档",
        "category": "business",
        "settings": {
            "font_name": "微软雅黑",
            "font_size": 11,
            "line_spacing": 1.5,
        }
    },
    "meeting_notes": {
        "name": "会议纪要",
        "description": "适用于会议记录、纪要文档",
        "category": "business",
        "settings": {
            "font_name": "宋体",
            "font_size": 12,
            "line_spacing": 1.5,
        }
    },
    "contract": {
        "name": "合同协议",
        "description": "适用于合同、协议等法律文档",
        "category": "legal",
        "settings": {
            "font_name": "仿宋",
            "font_size": 12,
            "line_spacing": 1.5,
        }
    },
    "academic_paper": {
        "name": "学术论文",
        "description": "适用于论文、研究报告",
        "category": "academic",
        "settings": {
            "font_name": "宋体",
            "font_size": 12,
            "line_spacing": 1.25,
        }
    },
}
