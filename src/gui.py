"""
DocPilot 图形界面

使用 PyQt6 构建的桌面应用
"""

import sys
from pathlib import Path
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QPushButton, QLabel, QFileDialog, QProgressBar, QListWidget,
    QComboBox, QTextEdit, QGroupBox, QMessageBox
)
from PyQt6.QtCore import Qt, QThread, pyqtSignal
from PyQt6.QtGui import QFont, QIcon

# 导入核心模块
sys.path.insert(0, str(Path(__file__).parent))
from core.formatter import DocumentFormatter
from core.converter import DocumentConverter
from core.batch import BatchProcessor
from core.template import BUILTIN_TEMPLATES


class FormatWorker(QThread):
    """排版工作线程"""
    progress = pyqtSignal(int, str)  # 进度值，状态文字
    finished = pyqtSignal(bool, str)  # 是否成功，消息
    
    def __init__(self, input_files, output_dir, template):
        super().__init__()
        self.input_files = input_files
        self.output_dir = output_dir
        self.template = template
    
    def run(self):
        try:
            processor = BatchProcessor()
            formatter = DocumentFormatter(self.template)
            
            results = []
            total = len(self.input_files)
            
            for i, file_path in enumerate(self.input_files):
                self.progress.emit(
                    int((i / total) * 100),
                    f"处理中：{Path(file_path).name}"
                )
                
                try:
                    output_path = Path(self.output_dir) / Path(file_path).name
                    formatter.format(file_path, str(output_path))
                    results.append(str(output_path))
                except Exception as e:
                    print(f"处理失败 {file_path}: {e}")
            
            self.progress.emit(100, "完成!")
            self.finished.emit(True, f"成功处理 {len(results)}/{total} 个文件")
            
        except Exception as e:
            self.finished.emit(False, f"处理失败：{str(e)}")


class DocPilotGUI:
    """DocPilot 图形界面"""
    
    def __init__(self, initial_file=None):
        """初始化界面"""
        self.app = QApplication(sys.argv)
        self.window = QMainWindow()
        self.window.setWindowTitle("DocPilot - AI 智能文档排版助手")
        self.window.setMinimumSize(800, 600)
        
        self.input_files = []
        self.output_dir = ""
        self.worker = None
        
        self._setup_ui()
        
        # 如果有初始文件，添加到列表
        if initial_file:
            self.input_files.append(initial_file)
            self._update_file_list()
    
    def _setup_ui(self):
        """设置 UI"""
        # 主部件
        main_widget = QWidget()
        self.window.setCentralWidget(main_widget)
        layout = QVBoxLayout(main_widget)
        layout.setSpacing(20)
        layout.setContentsMargins(20, 20, 20, 20)
        
        # 标题
        title = QLabel("📄 DocPilot - AI 智能文档排版助手")
        title.setFont(QFont("Microsoft YaHei", 18, QFont.Weight.Bold))
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(title)
        
        # 文件选择区域
        file_group = QGroupBox("1️⃣ 选择文件")
        file_layout = QVBoxLayout(file_group)
        
        # 文件列表
        self.file_list = QListWidget()
        self.file_list.setMinimumHeight(150)
        file_layout.addWidget(self.file_list)
        
        # 文件操作按钮
        file_btn_layout = QHBoxLayout()
        
        add_btn = QPushButton("➕ 添加文件")
        add_btn.clicked.connect(self._add_files)
        file_btn_layout.addWidget(add_btn)
        
        add_dir_btn = QPushButton("📁 添加文件夹")
        add_dir_btn.clicked.connect(self._add_directory)
        file_btn_layout.addWidget(add_dir_btn)
        
        remove_btn = QPushButton("➖ 移除选中")
        remove_btn.clicked.connect(self._remove_selected)
        file_btn_layout.addWidget(remove_btn)
        
        clear_btn = QPushButton("🗑️ 清空列表")
        clear_btn.clicked.connect(self._clear_files)
        file_btn_layout.addWidget(clear_btn)
        
        file_layout.addLayout(file_btn_layout)
        layout.addWidget(file_group)
        
        # 设置区域
        settings_group = QGroupBox("2️⃣ 排版设置")
        settings_layout = QHBoxLayout(settings_group)
        
        # 模板选择
        settings_layout.addWidget(QLabel("选择模板:"))
        self.template_combo = QComboBox()
        for name, config in BUILTIN_TEMPLATES.items():
            self.template_combo.addItem(f"{config['name']} ({name})", name)
        settings_layout.addWidget(self.template_combo)
        
        # 输出目录
        settings_layout.addWidget(QLabel("输出目录:"))
        self.output_edit = QTextEdit()
        self.output_edit.setMaximumHeight(30)
        self.output_edit.setPlaceholderText("选择输出目录...")
        settings_layout.addWidget(self.output_edit)
        
        browse_btn = QPushButton("浏览...")
        browse_btn.clicked.connect(self._browse_output)
        settings_layout.addWidget(browse_btn)
        
        layout.addWidget(settings_group)
        
        # 进度区域
        progress_group = QGroupBox("3️⃣ 处理进度")
        progress_layout = QVBoxLayout(progress_group)
        
        self.progress_bar = QProgressBar()
        self.progress_bar.setMinimum(0)
        self.progress_bar.setMaximum(100)
        progress_layout.addWidget(self.progress_bar)
        
        self.status_label = QLabel("就绪")
        self.status_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        progress_layout.addWidget(self.status_label)
        
        layout.addWidget(progress_group)
        
        # 开始按钮
        self.start_btn = QPushButton("🚀 开始排版")
        self.start_btn.setMinimumHeight(50)
        self.start_btn.setFont(QFont("Microsoft YaHei", 14, QFont.Weight.Bold))
        self.start_btn.clicked.connect(self._start_formatting)
        layout.addWidget(self.start_btn)
        
        # 状态栏
        self.window.statusBar().showMessage("欢迎使用 DocPilot!")
    
    def _add_files(self):
        """添加文件"""
        files, _ = QFileDialog.getOpenFileNames(
            self.window,
            "选择文档",
            "",
            "Word 文档 (*.docx *.doc);;PDF 文件 (*.pdf);;Markdown 文件 (*.md);;所有文件 (*.*)"
        )
        
        if files:
            self.input_files.extend(files)
            self._update_file_list()
    
    def _add_directory(self):
        """添加文件夹"""
        directory = QFileDialog.getExistingDirectory(
            self.window,
            "选择文件夹"
        )
        
        if directory:
            dir_path = Path(directory)
            # 收集所有文档
            extensions = ['*.docx', '*.doc', '*.pdf', '*.md', '*.txt']
            for ext in extensions:
                files = dir_path.glob(ext)
                for file in files:
                    self.input_files.append(str(file))
            self._update_file_list()
    
    def _remove_selected(self):
        """移除选中文件"""
        current_row = self.file_list.currentRow()
        if current_row >= 0:
            self.file_list.takeItem(current_row)
            self.input_files.pop(current_row)
    
    def _clear_files(self):
        """清空列表"""
        self.file_list.clear()
        self.input_files = []
    
    def _update_file_list(self):
        """更新文件列表"""
        self.file_list.clear()
        for file in self.input_files:
            self.file_list.addItem(Path(file).name)
    
    def _browse_output(self):
        """浏览输出目录"""
        directory = QFileDialog.getExistingDirectory(
            self.window,
            "选择输出目录"
        )
        
        if directory:
            self.output_dir = directory
            self.output_edit.setText(directory)
    
    def _start_formatting(self):
        """开始排版"""
        if not self.input_files:
            QMessageBox.warning(self.window, "警告", "请先添加文件!")
            return
        
        if not self.output_dir:
            QMessageBox.warning(self.window, "警告", "请选择输出目录!")
            return
        
        # 禁用按钮
        self.start_btn.setEnabled(False)
        self.start_btn.setText("处理中...")
        
        # 获取模板
        template = self.template_combo.currentData()
        
        # 创建工作线程
        self.worker = FormatWorker(self.input_files, self.output_dir, template)
        self.worker.progress.connect(self._on_progress)
        self.worker.finished.connect(self._on_finished)
        self.worker.start()
    
    def _on_progress(self, value, message):
        """更新进度"""
        self.progress_bar.setValue(value)
        self.status_label.setText(message)
        self.window.statusBar().showMessage(message)
    
    def _on_finished(self, success, message):
        """处理完成"""
        self.start_btn.setEnabled(True)
        self.start_btn.setText("🚀 开始排版")
        
        if success:
            QMessageBox.information(self.window, "成功", message)
            self.window.statusBar().showMessage("处理完成!")
        else:
            QMessageBox.critical(self.window, "错误", message)
        
        self.progress_bar.setValue(0)
    
    def run(self):
        """运行应用"""
        self.window.show()
        sys.exit(self.app.exec())


def main():
    """主函数"""
    import argparse
    
    parser = argparse.ArgumentParser(description="DocPilot GUI")
    parser.add_argument("file", nargs="?", help="初始文件路径")
    args = parser.parse_args()
    
    app = DocPilotGUI(args.file if hasattr(args, 'file') else None)
    app.run()


if __name__ == '__main__':
    main()
