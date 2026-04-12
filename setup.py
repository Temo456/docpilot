"""
DocPilot 安装配置
"""

from setuptools import setup, find_packages
from pathlib import Path

# 读取 README
this_directory = Path(__file__).parent
long_description = (this_directory / "README.md").read_text(encoding='utf-8')

# 读取 requirements
requirements = (this_directory / "requirements.txt").read_text().splitlines()
requirements = [r.strip() for r in requirements if r.strip() and not r.startswith('#')]

setup(
    name="docpilot",
    version="0.1.0",
    author="DocPilot Team",
    author_email="your.email@example.com",
    description="AI 驱动的智能文档排版助手",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourname/DocPilot",
    license="MIT",
    
    # 包配置
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    
    # 包含的文件
    package_data={
        "templates": ["**/*.json", "**/*.docx"],
    },
    
    # 入口点
    entry_points={
        "console_scripts": [
            "docpilot=cli:main",
        ],
    },
    
    # 依赖
    install_requires=requirements,
    
    # Python 版本要求
    python_requires=">=3.8",
    
    # 分类
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: End Users/Desktop",
        "Topic :: Office/Business :: Office/Suites",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Operating System :: Microsoft :: Windows",
        "Operating System :: MacOS",
        "Operating System :: POSIX :: Linux",
    ],
    
    # 关键词
    keywords="document formatting typesetting office productivity AI",
)
