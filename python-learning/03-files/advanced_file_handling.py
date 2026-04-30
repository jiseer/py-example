"""
Python 高级文件处理教程
演示了文件系统操作、文件监控、压缩、序列化等高级功能
"""

import os
import shutil
import zipfile
import tarfile
import json
import pickle
import csv
import xml.etree.ElementTree as ET
from pathlib import Path
import tempfile
import glob

# 1. 文件系统高级操作
print("=== 文件系统高级操作 ===")

# 使用pathlib进行更高级的路径操作
current_path = Path.cwd()
print(f"当前路径: {current_path}")

# 路径组合
sub_path = current_path / "python-learning" / "test_dir"
print(f"组合路径: {sub_path}")

# 文件系统属性
test_file = Path("test_advanced.txt")
if test_file.exists():
    print(f"文件大小: {test_file.stat().st_size} bytes")
    print(f"修改时间: {test_file.stat().st_mtime}")
    print(f"文件权限: {oct(test_file.stat().st_mode)}")
else:
    test_file.touch()
    print(f"创建文件: {test_file}")

# 查找文件
print("\n查找Python文件:")
py_files = list(Path("/Users/zj/Desktop/test/py").rglob("*.py"))
for file in py_files[:5]:  # 只显示前5个
    print(f"找到文件: {file}")

# 2. 文件压缩和解压
print("\n=== 文件压缩和解压 ===")

# 创建测试文件
with open("test1.txt", "w") as f:
    f.write("这是测试文件1\n")
with open("test2.txt", "w") as f:
    f.write("这是测试文件2\n")

# ZIP压缩
def create_zip_file():
    """创建ZIP压缩文件"""
    with zipfile.ZipFile("test.zip", "w") as zipf:
        zipf.write("test1.txt")
        zipf.write("test2.txt")
        zipf.write("advanced_file_handling.py")  # 添加当前文件
    print("ZIP文件创建成功: test.zip")

create_zip_file()

# 解压ZIP文件
def extract_zip_file():
    """解压ZIP文件"""
    with zipfile.ZipFile("test.zip", "r") as zipf:
        zipf.extractall("extracted_files")
    print("ZIP文件解压成功")

extract_zip_file()

# TAR压缩
def create_tar_file():
    """创建TAR压缩文件"""
    with tarfile.open("test.tar.gz", "w:gz") as tar:
        tar.add("test1.txt")
        tar.add("test2.txt")
    print("TAR.GZ文件创建成功: test.tar.gz")

create_tar_file()

# 3. 文件监控
print("\n=== 文件监控 ===")

import time
import threading
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

class MyEventHandler(FileSystemEventHandler):
    """自定义文件系统事件处理器"""
    def on_modified(self, event):
        if not event.is_directory:
            print(f"文件被修改: {event.src_path}")

    def on_created(self, event):
        if not event.is_directory:
            print(f"文件被创建: {event.src_path}")

    def on_deleted(self, event):
        if not event.is_directory:
            print(f"文件被删除: {event.src_path}")

def file_monitor_demo():
    """文件监控演示"""
    event_handler = MyEventHandler()
    observer = Observer()
    observer.schedule(event_handler, path=".", recursive=False)
    observer.start()

    print("文件监控已启动...")

    # 模拟文件操作
    time.sleep(1)
    with open("monitor_test.txt", "w") as f:
        f.write("监控测试\n")

    time.sleep(1)
    with open("monitor_test.txt", "a") as f:
        f.write("追加内容\n")

    time.sleep(1)
    os.remove("monitor_test.txt")

    time.sleep(2)
    observer.stop()
    observer.join()
    print("文件监控已停止")

# 简化版的监控演示
print("简化版文件监控演示:")
file_operations = [
    ("创建文件", lambda: open("simple_monitor.txt", "w").write("简单监控测试\n")),
    ("修改文件", lambda: open("simple_monitor.txt", "a").write("追加内容\n")),
    ("删除文件", lambda: os.remove("simple_monitor.txt"))
]

for op_name, op_func in file_operations:
    print(f"操作: {op_name}")
    op_func()
    time.sleep(1)

# 4. 文件批处理
print("\n=== 文件批处理 ===")

def batch_rename_files():
    """批量重命名文件"""
    # 创建测试文件
    for i in range(5):
        with open(f"file_{i}.txt", "w") as f:
            f.write(f"这是文件 {i}\n")

    print("批量重命名前:")
    for file in os.listdir("."):
        if file.startswith("file_"):
            print(file)

    # 批量重命名
    for filename in os.listdir("."):
        if filename.startswith("file_"):
            new_name = filename.replace("file_", "renamed_")
            os.rename(filename, new_name)

    print("\n批量重命名后:")
    for file in os.listdir("."):
        if file.startswith("renamed_"):
            print(file)

    # 清理
    for file in os.listdir("."):
        if file.startswith("renamed_"):
            os.remove(file)

def batch_delete_files():
    """批量删除文件"""
    pattern = "*.py"
    files_to_delete = glob.glob(pattern)
    print(f"找到 {len(files_to_delete)} 个.py文件")

    for file in files_to_delete[:3]:  # 只删除前3个作为演示
        print(f"删除文件: {file}")
        os.remove(file)

batch_rename_files()
print()
# batch_delete_files()

# 5. 内存映射文件
print("\n=== 内存映射文件 ===")

def memory_mapped_file_demo():
    """内存映射文件演示"""
    import mmap

    # 创建大文件
    with open("large_file.txt", "wb") as f:
        f.write(b"Hello, World! " * 1000000)

    print("使用内存映射文件:")

    # 使用内存映射读取文件
    with open("large_file.txt", "r+b") as f:
        with mmap.mmap(f.fileno(), 0, access=mmap.ACCESS_READ) as mm:
            # 读取前100个字符
            print(f"前100个字符: {mm.read(100).decode()}")

            # 搜索
            pos = mm.find(b"World")
            if pos != -1:
                print(f"找到'World'的位置: {pos}")

    # 清理
    os.remove("large_file.txt")

memory_mapped_file_demo()

# 6. 文件版本控制
print("\n=== 文件版本控制 ===")

def version_control_demo():
    """简单的文件版本控制演示"""
    class SimpleVersionControl:
        def __init__(self, filename):
            self.filename = filename
            self.version = 0
            self.versions = {}

        def save(self, content):
            """保存文件的一个版本"""
            self.version += 1
            version_file = f"{self.filename}.v{self.version}"
            with open(version_file, "w") as f:
                f.write(content)
            self.versions[self.version] = version_file
            print(f"版本 {self.version} 已保存")

        def load(self, version):
            """加载指定版本的文件"""
            if version in self.versions:
                with open(self.versions[version], "r") as f:
                    return f.read()
            return None

    # 使用版本控制
    vc = SimpleVersionControl("versioned_file")

    # 保存多个版本
    vc.save("这是第一版内容")
    vc.save("这是第二版内容，添加了更多内容")
    vc.save("这是第三版内容，最后的版本")

    # 加载版本
    print("\n加载第二版内容:")
    print(vc.load(2))

    # 清理版本文件
    for version_file in os.listdir("."):
        if version_file.startswith("versioned_file.v"):
            os.remove(version_file)

version_control_demo()

# 清理测试文件
cleanup_files = ["test_advanced.txt", "test.zip", "test.tar.gz", "extracted_files"]
for file in cleanup_files:
    if os.path.isfile(file):
        os.remove(file)
    elif os.path.isdir(file):
        shutil.rmtree(file)

print("\n=== 高级文件处理教程完成 ===")