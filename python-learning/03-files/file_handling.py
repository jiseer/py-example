"""
Python File Handling Examples
Demonstrates various file operations including reading, writing, and different file formats
"""

import json
import csv
import os
from pathlib import Path

# 1. 基本文件操作
print("=== 基本文件操作 ===")

# 为测试文件创建目录
os.makedirs("test_files", exist_ok=True)

# 写入文件
with open("test_files/sample.txt", "w") as f:
    f.write("Hello, World!\n")
    f.write("This is a test file.\n")
    f.write("Python file handling is easy.\n")

print("文件创建并写入成功")

# Reading from a file
print("\n=== READING FROM FILES ===")

# Read all content at once
with open("test_files/sample.txt", "r") as f:
    content = f.read()
    print("All content at once:")
    print(content)

# Read line by line
with open("test_files/sample.txt", "r") as f:
    print("\nReading line by line:")
    for line in f:
        print(f"Line: {line.strip()}")

# Read specific number of characters
with open("test_files/sample.txt", "r") as f:
    print("\nReading first 10 characters:")
    partial_content = f.read(10)
    print(f"'{partial_content}'")

# 2. 不同的文件模式
print("\n=== 不同的文件模式 ===")

# 追加模式
with open("test_files/sample.txt", "a") as f:
    f.write("This line was appended.\n")

# 以二进制模式读取
with open("test_files/sample.txt", "rb") as f:
    binary_content = f.read()
    print(f"\n二进制内容: {binary_content}")

# 以二进制模式写入
with open("test_files/binary_file.bin", "wb") as f:
    f.write(b'\x00\x01\x02\x03\x04\x05')

# 3. 使用pathlib
print("\n=== 使用pathlib ===")

# Path对象
file_path = Path("test_files/sample.txt")
print(f"文件路径: {file_path}")
print(f"文件存在: {file_path.exists()}")
print(f"文件大小: {file_path.stat().st_size} 字节")

# 使用pathlib读取
content = file_path.read_text()
print(f"\n使用pathlib读取的内容:\n{content}")

# 使用pathlib写入
file_path.write_text("New content written with pathlib.\nThis is the second line.")

# 4. CSV 文件处理
print("\n=== CSV 文件处理 ===")

# 创建CSV数据
csv_data = [
    ["Name", "Age", "City"],
    ["Alice", 25, "New York"],
    ["Bob", 30, "Los Angeles"],
    ["Charlie", 35, "Chicago"]
]

# 写入CSV文件
with open("test_files/data.csv", "w", newline="") as csvfile:
    writer = csv.writer(csvfile)
    writer.writerows(csv_data)
print("CSV文件已创建")

# 读取CSV文件
with open("test_files/data.csv", "r") as csvfile:
    reader = csv.reader(csvfile)
    print("\n读取CSV:")
    for row in reader:
        print(row)

# 使用字典形式的CSV数据
csv_data_dict = [
    {"Name": "Alice", "Age": 25, "City": "New York"},
    {"Name": "Bob", "Age": 30, "City": "Los Angeles"},
    {"Name": "Charlie", "Age": 35, "City": "Chicago"}
]

# 使用字典写入CSV
with open("test_files/data_dict.csv", "w", newline="") as csvfile:
    fieldnames = ["Name", "Age", "City"]
    writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(csv_data_dict)
print("字典CSV文件已创建")

# 使用字典读取CSV
with open("test_files/data_dict.csv", "r") as csvfile:
    reader = csv.DictReader(csvfile)
    print("\n读取字典CSV:")
    for row in reader:
        print(f"姓名: {row['Name']}, 年龄: {row['Age']}, 城市: {row['City']}")

# 5. JSON 文件处理
print("\n=== JSON 文件处理 ===")

# 创建JSON数据
json_data = {
    "name": "Python 学习项目",
    "version": "1.0",
    "description": "综合Python示例",
    "topics": [
        "Basics",
        "OOP",
        "File Handling",
        "Exception Handling",
        "Functions"
    ],
    "author": {
        "name": "Claude",
        "email": "claude@example.com"
    }
}

# 写入JSON文件
with open("test_files/data.json", "w") as jsonfile:
    json.dump(json_data, jsonfile, indent=4)
print("JSON文件已创建")

# 读取JSON文件
with open("test_files/data.json", "r") as jsonfile:
    loaded_data = json.load(jsonfile)
    print("\n加载的JSON数据:")
    print(f"名称: {loaded_data['name']}")
    print(f"主题: {loaded_data['topics']}")
    print(f"作者: {loaded_data['author']['name']}")

# 6. 文件上下文管理器
print("\n=== 文件上下文管理器 ===")

class FileManager:
    """
    自定义文件操作上下文管理器
    提供安全的文件操作，自动处理文件打开和关闭
    """

    def __init__(self, filename, mode):
        """
        初始化文件管理器

        参数：
            filename (str): 文件名
            mode (str): 文件打开模式（'r', 'w', 'a', 'b'等）
        """
        self.filename = filename
        self.mode = mode
        self.file = None

    def __enter__(self):
        """
        进入上下文管理器
        打开文件并返回文件对象
        """
        self.file = open(self.filename, self.mode)
        return self.file

    def __exit__(self, exc_type, exc_val, exc_tb):
        """
        退出上下文管理器
        自动关闭文件
        """
        if self.file:
            self.file.close()
        # 返回False以传播异常
        return False

# 使用自定义上下文管理器
with FileManager("test_files/context_test.txt", "w") as f:
    f.write("This file was created using a custom context manager.\n")
    f.write("This is line 2.\n")
    f.write("This is line 3.\n")
print("使用上下文管理器创建的文件已完成")

# 7. 带错误处理的文件操作
print("\n=== 带错误处理的文件操作 ===")

def safe_file_read(filename):
    """
    安全地读取文件，包含错误处理

    参数：
        filename (str): 要读取的文件名

    返回：
        str: 文件内容或错误信息
    """
    try:
        with open(filename, "r") as f:
            return f.read()
    except FileNotFoundError:
        return f"错误：文件 '{filename}' 不存在"
    except PermissionError:
        return f"错误：读取 '{filename}' 时权限被拒绝"
    except Exception as e:
        return f"未知错误: {str(e)}"

# 测试不存在的文件
print(safe_file_read("non_existent.txt"))

# 测试存在的文件
print(safe_file_read("test_files/sample.txt"))

# 8. 文件搜索和过滤
print("\n=== 文件搜索和过滤 ===")

def find_files(directory, extension):
    """
    在目录中查找特定扩展名的文件

    参数：
        directory (str): 搜索目录
        extension (str): 文件扩展名（不带点）

    返回：
        list: 找到的文件名列表
    """
    found_files = []
    for file in os.listdir(directory):
        if file.endswith(f".{extension}"):
            found_files.append(file)
    return found_files

def filter_lines(filename, keyword):
    """
    过滤包含特定关键词的行

    参数：
        filename (str): 要搜索的文件名
        keyword (str): 要搜索的关键词

    返回：
        list: 包含关键词的行列表
    """
    matching_lines = []
    try:
        with open(filename, "r") as f:
            for line in f:
                if keyword.lower() in line.lower():
                    matching_lines.append(line.strip())
    except FileNotFoundError:
        return []
    return matching_lines

# 查找所有Python文件
python_files = find_files(".", "py")
print(f"找到的Python文件: {python_files}")

# 过滤包含"python"的行
lines_with_python = filter_lines("test_files/sample.txt", "python")
print(f"包含'python'的行: {lines_with_python}")

# 9. 文件压缩
print("\n=== 文件压缩 ===")

import zipfile
import gzip

# 创建ZIP文件
with zipfile.ZipFile("test_files/archive.zip", "w") as zipf:
    zipf.write("test_files/sample.txt", "sample.txt")
    zipf.write("test_files/data.csv", "data.csv")
print("ZIP压缩包已创建")

# 从ZIP文件中解压
with zipfile.ZipFile("test_files/archive.zip", "r") as zipf:
    zipf.extractall("test_files/extracted")
print("ZIP压缩包已解压")

# 创建gzip压缩文件
with open("test_files/sample.txt", "rb") as f_in:
    with gzip.open("test_files/sample.txt.gz", "wb") as f_out:
        f_out.writelines(f_in)
print("gzip压缩文件已创建")

# 10. 文件监控（基础）
print("\n=== 文件监控（基础） ===")

def monitor_file_changes(filename, check_interval=2):
    """
    监控文件变化（简化版本）
    通过检查文件修改时间来检测文件变化

    参数：
        filename (str): 要监控的文件名
        check_interval (int): 检查间隔（秒）
    """
    import time

    try:
        # 获取初始修改时间
        mtime = os.path.getmtime(filename)
        print(f"监控 {filename}（初始修改时间: {mtime}）")

        for _ in range(5):  # 检查5次
            time.sleep(check_interval)
            new_mtime = os.path.getmtime(filename)

            if new_mtime > mtime:
                print(f"文件已修改！新修改时间: {new_mtime}")
                mtime = new_mtime
            else:
                print(f"未检测到变化（修改时间: {new_mtime}）")

    except FileNotFoundError:
        print(f"未找到用于监控的文件 {filename}")

# 开始文件监控
# monitor_file_changes("test_files/sample.txt")

print("\n=== 文件处理示例结束 ===")