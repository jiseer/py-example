"""
Python 文件格式示例
演示处理各种文件格式，包括：
- 文本文件
- CSV 文件
- JSON 文件
- XML 文件
- YAML 文件
- Excel 文件
- 配置文件
"""

import json
import csv
import yaml
import xml.etree.ElementTree as ET
import configparser
from pathlib import Path
import os

# 创建测试目录
os.makedirs("test_files", exist_ok=True)

# 1. 文本文件格式演示
print("=== 文本文件格式 ===")

# 不同的文本编码数据
data_utf8 = "Hello World! 你好世界! こんにちは!\n"
data_latin1 = "Café Résumé Naïve\n"

# 使用UTF-8编码写入文件
with open("test_files/utf8.txt", "w", encoding="utf-8") as f:
    f.write(data_utf8)

# 使用Latin-1编码写入文件
with open("test_files/latin1.txt", "w", encoding="latin-1") as f:
    f.write(data_latin1)

print("已创建不同编码的文本文件")

# 使用正确的编码读取文件
with open("test_files/utf8.txt", "r", encoding="utf-8") as f:
    print(f"UTF-8 内容: {f.read()}")

with open("test_files/latin1.txt", "r", encoding="latin-1") as f:
    print(f"Latin-1 内容: {f.read()}")

# 2. CSV 文件格式演示
print("\n=== CSV 文件格式 ===")

# 简单的CSV数据
simple_csv = """姓名,年龄,城市
Alice,25,纽约
Bob,30,洛杉矶
Charlie,35,芝加哥"""

# 写入CSV文件
with open("test_files/simple.csv", "w") as f:
    f.write(simple_csv)

# 读取CSV文件
with open("test_files/simple.csv", "r") as f:
    print("CSV 内容:")
    for line in f:
        print(line.strip())

# 带引号和逗号的复杂数据
complex_csv = """产品名称,描述,价格
"产品A","一个很好的产品",19.99
"产品B","另一个带逗号的产品",29.99
"产品C","\"带引号\"的产品",39.99"""

with open("test_files/complex.csv", "w") as f:
    f.write(complex_csv)

# 读取复杂数据的CSV
with open("test_files/complex.csv", "r") as f:
    print("\n复杂数据CSV内容:")
    reader = csv.reader(f)
    for row in reader:
        print(row)

# 3. JSON 文件格式演示
print("\n=== JSON 文件格式 ===")

# 简单JSON数据
simple_json = {
    "name": "Python 学习项目",
    "version": "1.0",
    "description": "一个综合的Python学习项目"
}

# 写入JSON文件
with open("test_files/simple.json", "w") as f:
    json.dump(simple_json, f, indent=2)

# 读取JSON文件
with open("test_files/simple.json", "r") as f:
    loaded = json.load(f)
    print("简单JSON:")
    print(json.dumps(loaded, indent=2))

# 嵌套JSON数据
nested_json = {
    "company": {
        "name": "科技公司",
        "departments": [
            {
                "name": "工程部",
                "employees": 50
            },
            {
                "name": "市场部",
                "employees": 30
            }
        ]
    }
}

with open("test_files/nested.json", "w") as f:
    json.dump(nested_json, f, indent=2)

# 4. YAML 文件格式演示
print("\n=== YAML 文件格式 ===")

# 示例YAML数据
yaml_data = """
company: 科技公司
departments:
  - name: 工程部
    employees: 50
  - name: 市场部
    employees: 30
  - name: 销售部
    employees: 20
location: "旧金山"
is_active: true
founded: 2010
"""

# 写入YAML文件
with open("test_files/config.yaml", "w") as f:
    f.write(yaml_data)

# 读取YAML文件
with open("test_files/config.yaml", "r") as f:
    config = yaml.safe_load(f)
    print("YAML 配置:")
    print(yaml.dump(config, default_flow_style=False))

# 5. XML 文件格式演示
print("\n=== XML 文件格式 ===")

# 示例XML数据
xml_data = """<?xml version="1.0"?>
<catalog>
    <book id="1">
        <title>Python 基础教程</title>
        <author>张三</author>
        <price>29.99</price>
        <category>编程</category>
    </book>
    <book id="2">
        <title>Python 高级教程</title>
        <author>李四</author>
        <price>39.99</price>
        <category>编程</category>
    </book>
</catalog>"""

# 写入XML文件
with open("test_files/books.xml", "w") as f:
    f.write(xml_data)

# 解析并读取XML文件
tree = ET.parse("test_files/books.xml")
root = tree.getroot()

print("XML 图书目录:")
for book in root.findall('book'):
    title = book.find('title').text
    author = book.find('author').text
    price = book.find('price').text
    print(f"书名: {title}, 作者: {author}, 价格: {price}")

# 6. INI/配置文件格式演示
print("\n=== INI/配置文件格式 ===")

# 示例INI数据
ini_data = """[database]
host = localhost
port = 5432
username = admin
password = secret
database = myapp

[server]
host = 0.0.0.0
port = 8000
debug = true

[logging]
level = INFO
file = app.log
"""

# 写入INI文件
with open("test_files/config.ini", "w") as f:
    f.write(ini_data)

# 读取INI文件
config = configparser.ConfigParser()
config.read("test_files/config.ini")

print("INI 配置:")
print(f"数据库主机: {config['database']['host']}")
print(f"服务器端口: {config['server']['port']}")
print(f"日志级别: {config['logging']['level']}")

# 7. CSV 转 JSON 格式转换
print("\n=== CSV 转 JSON 转换 ===")

# 要转换的CSV数据
csv_to_convert = """姓名,年龄,城市,职业
Alice,25,纽约,工程师
Bob,30,洛杉矶,设计师
Charlie,35,芝加哥,开发者"""

# 写入CSV文件
with open("test_files/people.csv", "w") as f:
    f.write(csv_to_convert)

# 读取CSV并转换为JSON
csv_data = []
with open("test_files/people.csv", "r") as f:
    reader = csv.DictReader(f)
    for row in reader:
        csv_data.append(row)

# 写入JSON文件
with open("test_files/people.json", "w") as f:
    json.dump(csv_data, f, indent=2)

print("CSV转JSON完成:")
with open("test_files/people.json", "r") as f:
    print(f.read())

# 8. 二进制文件格式演示
print("\n=== 二进制文件格式 ===")

# 写入二进制数据
binary_data = bytes([i for i in range(256)])
with open("test_files/binary_data.bin", "wb") as f:
    f.write(binary_data)

# 读取二进制数据
with open("test_files/binary_data.bin", "rb") as f:
    read_data = f.read(10)  # 读取前10个字节
    print(f"二进制数据（前10字节）: {read_data}")

# 9. Pickle 文件格式（Python专用）
print("\n=== Pickle 文件格式 ===")

import pickle

# 要序列化的数据
data_to_pickle = {
    "name": "Python 学习",
    "topics": ["基础", "面向对象", "文件处理"],
    "created": "2026-04-30"
}

# 写入pickle文件
with open("test_files/data.pickle", "wb") as f:
    pickle.dump(data_to_pickle, f)

# 读取pickle文件
with open("test_files/data.pickle", "rb") as f:
    unpickled_data = pickle.load(f)
    print("反序列化数据:")
    print(unpickled_data)

# 10. CSV 数据处理
print("\n=== CSV 数据处理 ===")

# 大型CSV数据
large_csv_data = []
for i in range(1000):
    large_csv_data.append([f"产品_{i}", f"描述_{i}", f"{i*10}.99"])

# 写入大型CSV文件
with open("test_files/large_data.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["ID", "描述", "价格"])
    writer.writerows(large_csv_data)

# 处理大型CSV文件（示例处理）
print("正在处理大型CSV文件...")
with open("test_files/large_data.csv", "r") as f:
    reader = csv.reader(f)
    header = next(reader)  # 跳过表头
    total_rows = sum(1 for _ in reader)
    print(f"CSV总行数: {total_rows}")

# 11. JSON Schema 验证
print("\n=== JSON Schema 验证 ===")

from jsonschema import validate
from jsonschema.exceptions import ValidationError

# 定义Schema模式
schema = {
    "type": "object",
    "properties": {
        "name": {"type": "string"},
        "age": {"type": "number", "minimum": 0},
        "email": {"type": "string", "format": "email"}
    },
    "required": ["name", "age"]
}

# 有效数据
valid_data = {
    "name": "Alice",
    "age": 25,
    "email": "alice@example.com"
}

# 无效数据
invalid_data = {
    "name": "Bob",
    "age": -5,  # 无效年龄（不能为负数）
    "email": "invalid-email"  # 无效邮箱格式
}

# 验证有效数据
try:
    validate(valid_data, schema)
    print("有效数据通过验证")
except ValidationError as e:
    print(f"有效数据验证失败: {e}")

# 验证无效数据
try:
    validate(invalid_data, schema)
    print("无效数据通过验证")
except ValidationError as e:
    print(f"无效数据验证失败: {e}")

print("\n=== 文件格式示例结束 ===")