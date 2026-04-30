"""
Python 文件操作基础教程
演示了基本的文件读写操作、文件系统操作等内容
"""

import os
import shutil
import tempfile
from pathlib import Path

# 1. 文件和路径操作基础
print("=== 文件和路径操作基础 ===")

# 获取当前工作目录
current_dir = os.getcwd()
print(f"当前工作目录: {current_dir}")

# 创建目录
os.makedirs("test_dir", exist_ok=True)
print("创建目录: test_dir")

# 检查文件或目录是否存在
print(f"test_dir是否存在: {os.path.exists('test_dir')}")
print(f"test.txt是否存在: {os.path.exists('test.txt')}")

# 获取文件信息
if os.path.exists('test_dir'):
    print(f"test_dir是否是目录: {os.path.isdir('test_dir')}")

# 使用Path对象进行路径操作
path = Path("test_dir")
print(f"使用Path对象: {path.absolute()}")

# 2. 文件读写基础
print("\n=== 文件读写基础 ===")

# 写入文件
with open("hello.txt", "w", encoding="utf-8") as f:
    f.write("Hello, World!\n")
    f.write("这是中文测试。\n")
    f.write("File operations in Python.\n")

print("文件写入完成")

# 读取文件
with open("hello.txt", "r", encoding="utf-8") as f:
    content = f.read()
    print("文件内容:")
    print(content)

# 3. 文件模式详解
print("\n=== 文件模式详解 ===")

# 不同模式示例
modes = [
    ("r", "读取模式（默认）"),
    ("w", "写入模式（覆盖）"),
    ("a", "追加模式"),
    ("r+", "读写模式"),
    ("w+", "读写模式（覆盖）"),
    ("a+", "读写模式（追加）"),
    ("b", "二进制模式")
]

for mode, desc in modes:
    print(f"{mode}: {desc}")

# 实际演示不同模式
# 写入模式
with open("demo_w.txt", "w") as f:
    f.write("这是写入模式\n")

# 追加模式
with open("demo_w.txt", "a") as f:
    f.write("这是追加的内容\n")

# 读取模式
with open("demo_w.txt", "r") as f:
    print("demo_w.txt内容:")
    print(f.read())

# 4. 文件上下文管理器
print("\n=== 文件上下文管理器 ===")

class FileHandler:
    """自定义文件处理器"""
    def __init__(self, filename, mode):
        self.filename = filename
        self.mode = mode
        self.file = None

    def __enter__(self):
        self.file = open(self.filename, self.mode)
        return self.file

    def __exit__(self, exc_type, exc_val, exc_tb):
        if self.file:
            self.file.close()
        if exc_type is not None:
            print(f"发生异常: {exc_type}")
        return True

# 使用自定义文件处理器
with FileHandler("custom_handler.txt", "w") as f:
    f.write("使用自定义文件处理器\n")

# 5. 文件操作实用函数
print("\n=== 文件操作实用函数 ===")

def copy_file(src, dst):
    """复制文件"""
    shutil.copy(src, dst)
    print(f"文件已从 {src} 复制到 {dst}")

def move_file(src, dst):
    """移动文件"""
    shutil.move(src, dst)
    print(f"文件已从 {src} 移动到 {dst}")

def delete_file(filename):
    """删除文件"""
    if os.path.exists(filename):
        os.remove(filename)
        print(f"文件 {filename} 已删除")
    else:
        print(f"文件 {filename} 不存在")

# 创建临时文件
with tempfile.NamedTemporaryFile(mode="w", delete=False) as temp_file:
    temp_file.write("这是一个临时文件\n")
    temp_path = temp_file.name

print(f"临时文件创建在: {temp_path}")

# 测试文件操作
copy_file("hello.txt", "hello_copy.txt")
move_file("hello_copy.txt", "hello_moved.txt")
# delete_file("hello_moved.txt")

# 6. 文件系统遍历
print("\n=== 文件系统遍历 ===")

def list_files(directory):
    """列出目录下的所有文件"""
    print(f"\n列出 {directory} 下的文件:")
    for root, dirs, files in os.walk(directory):
        level = root.replace(directory, '').count(os.sep)
        indent = ' ' * 2 * level
        print(f"{indent}{os.path.basename(root)}/")
        subindent = ' ' * 2 * (level + 1)
        for file in files:
            print(f"{subindent}{file}")

# 创建测试目录结构
os.makedirs("test_project/src", exist_ok=True)
os.makedirs("test_project/docs", exist_ok=True)

# 创建测试文件
with open("test_project/src/main.py", "w") as f:
    f.write("print('Hello World')\n")

with open("test_project/src/utils.py", "w") as f:
    f.write("def helper():\n    pass\n")

with open("test_project/docs/readme.md", "w") as f:
    f.write("# 项目文档\n")

# 列出文件结构
list_files("test_project")

# 清理测试文件
shutil.rmtree("test_project", ignore_errors=True)
shutil.rmtree("test_dir", ignore_errors=True)
os.remove("hello.txt")
os.remove("demo_w.txt")
os.remove("custom_handler.txt")

print("\n=== 文件操作基础教程完成 ===")