"""
Python 数据类型深入探索
演示各种数据类型及其操作
"""

# 1. 字符串操作
print("=== 字符串操作 ===")

text = "Hello, World!"  # 定义字符串
print(f"原始文本: {text}")

# 字符串方法（String methods）
"""
len()函数：返回字符串的长度
upper()方法：将字符串中所有字符转换为大写
lower()方法：将字符串中所有字符转换为小写
capitalize()方法：将字符串第一个字符大写，其余小写
title()方法：将字符串中每个单词的首字母大写
"""
print(f"字符串长度: {len(text)}")  # len()函数获取长度
print(f"大写转换: {text.upper()}")  # upper()转换为所有大写
print(f"小写转换: {text.lower()}")  # lower()转换为所有小写
print(f"首字母大写: {text.capitalize()}")  # capitalize()首字母大写
print(f"标题格式: {text.title()}")  # title()每个单词首字母大写

# 字符串切片（String slicing）
"""
字符串切片语法：[start:end:step]
- start：起始索引（包含），不写默认为0
- end：结束索引（不包含），不写默认为字符串末尾
- step：步长，不写默认为1
索引从0开始，-1表示最后一个字符
"""
print(f"第一个字符: {text[0]}")  # 索引从0开始
print(f"最后一个字符: {text[-1]}")  # -1表示最后一个
print(f"前5个字符: {text[:5]}")  # 从开始到第4个
print(f"第7-12个字符: {text[7:12]}")  # 从第7个到第11个

# 字符串格式化（String formatting）
"""
f-string格式化：在字符串前加f，可以在字符串中用{}包含变量
name = "Alice"  # 定义姓名变量
age = 25  # 定义年龄变量
formatted = f"我的名字是{name}，今年{age}岁。"  # f-string格式化
print(formatted)
"""
name = "Alice"  # 定义姓名变量
age = 25  # 定义年龄变量
formatted = f"我的名字是{name}，今年{age}岁。"  # f-string格式化
print(formatted)

# 2. 列表操作
print("\n=== 列表操作 ===")

fruits = ["apple", "banana", "cherry", "date", "elderberry"]  # 定义水果列表
print(f"原始列表: {fruits}")

# 列表方法（List methods）
"""
列表是Python中常用的数据结构，元素可重复且有序
append()方法：在列表末尾添加一个元素
remove()方法：移除列表中第一个匹配的元素
pop()方法：移除并返回指定位置的元素（默认最后一个）
insert()方法：在指定位置插入元素
"""
fruits.append("fig")  # append()在末尾添加元素
print(f"添加水果后: {fruits}")

fruits.remove("banana")  # remove()移除指定元素
print(f"删除香蕉后: {fruits}")

popped = fruits.pop()  # pop()移除并返回最后一个元素
print(f"弹出的元素: {popped}")
print(f"弹出后列表: {fruits}")

fruits.insert(1, "banana")  # insert()在指定位置插入元素
print(f"插入后列表: {fruits}")

# 列表切片（List slicing）
"""
列表切片和字符串切片语法相同：[start:end:step]
切片会创建一个新的列表，不影响原列表
"""
print(f"前3个水果: {fruits[:3]}")  # 切片获取前3个
print(f"最后2个水果: {fruits[-2:]}")  # 切片获取最后2个

# 3. 字典操作
print("\n=== 字典操作 ===")

student = {
    "name": "Bob",  # 键值对：姓名
    "age": 20,      # 键值对：年龄
    "major": "Computer Science",  # 键值对：专业
    "gpa": 3.8      # 键值对：GPA
}
print(f"原始字典: {student}")

# 字典是键值对的集合，键必须是唯一的，值可以是任何类型

# 访问字典值（Access dictionary values）
"""
两种访问字典值的方式：
1. 使用方括号：dict[key]
   - 如果键不存在会抛出KeyError
2. 使用get()方法：dict.get(key)
   - 如果键不存在返回None（可指定默认值）
"""
print(f"姓名: {student['name']}")  # 通过键获取值
print(f"年龄: {student.get('age')}")  # get()方法获取值

# 添加/更新字典值（Add/update values）
"""
字典是可变的，可以随时添加新的键值对或更新现有键的值
如果键��存在，update()会覆盖原有值
如果键不存在，update()会添加新的键值对
"""
student["year"] = 2  # 添加新键值对
student["gpa"] = 3.9  # 更新现有键的值
print(f"更新后字典: {student}")

# 删除字典值（Remove values）
"""
删除字典元素的方法：
pop(key)：删除指定键并返回对应的值
popitem()：随机删除一个键值对（Python 3.7+删除最后一个）
clear()：清空字典
del dict[key]：删除指定键
"""
removed_major = student.pop("major")  # pop()删除并返回值
print(f"删除的专业: {removed_major}")
print(f"删除后字典: {student}")

# 字典方法（Dictionary methods）
"""
字典常用方法：
keys()：返回所有键的视图
values()：返回所有值的视图
items()：返回所有键值对的视图
"""
print(f"所有键: {list(student.keys())}")  # 获取所有键
print(f"所有值: {list(student.values())}")  # 获取所有值
print(f"所有键值对: {list(student.items())}")  # 获取所有键值对

# 4. 集合操作
print("\n=== 集合操作 ===")

set1 = {1, 2, 3, 4, 5}  # 定义集合1
set2 = {4, 5, 6, 7, 8}  # 定义集合2
print(f"集合1: {set1}")
print(f"集合2: {set2}")

# 集合特性：
# - 元素唯一，自动去重
# - 无序，不保存插入顺序
# - 元素必须是可哈希的（不可变类型）

# 集合运算（Set operations）
"""
集合运算符：
| 或 union()：并集，两个集合的所有元素
& 或 intersection()：交集，两个集合共有的元素
- 或 difference()：差集，在第一个集合但不在第二个集合的元素
^ 或 symmetric_difference()：对称差集，只在其中一个集合的元素
"""
print(f"并集: {set1 | set2}")  # | 表示并集
print(f"交集: {set1 & set2}")  # & 表示交集
print(f"差集: {set1 - set2}")  # - 表示差集
print(f"对称差集: {set1 ^ set2}")  # ^ 表示对称差集

# 集合方法（Set methods）
"""
集合常用方法：
add()：添加单个元素
update()：添加多个元素
remove()：移除指定元素（不存在时报错）
discard()：移除指定元素（存在时也不报错）
clear()：清空集合
"""
set1.add(6)  # add()添加元素
print(f"添加元素后: {set1}")

set1.discard(3)  # discard()移除元素（不存在也不报错）
print(f"删除元素后: {set1}")

# 5. 元组操作
print("\n=== 元组操作 ===")

coordinates = (10, 20, 30)  # 定义坐标元组
print(f"坐标元组: {coordinates}")

# 元组特性：
# - 不可变：创建后不能修改、添加或删除元素
# - 有序：保持插入顺序
# - 可以包含不同类型的元素
# - 比列表更节省内存
# - 可以作为字典的键

# 元组访问元素：
# 使用索引访问，语法与列表相同
print(f"X坐标: {coordinates[0]}")  # 访问第一个元素
print(f"Y坐标: {coordinates[1]}")  # 访问第二个元素
print(f"Z坐标: {coordinates[2]}")  # 访问第三个元素

# 元组解包（Tuple unpacking）
"""
元组解包：将元组的每个元素赋值给对应的变量
变量的数量必须与元组的长度相同
"""
x, y, z = coordinates  # 将元组元素分别赋值给变量
print(f"解包 - X: {x}, Y: {y}, Z: {z}")

# 创建单元素元组（需要逗号）
"""
元组语法：
- 单元素元组必须在元素后加逗号：(value,)
- 多元素元组可以不加逗号：(value1, value2)
- 空元组：() 或 tuple()
"""
single_element = (42,)  # 单元素元组必须有逗号
print(f"单元素元组: {single_element}")
print(f"类型: {type(single_element)}")

# 6. 范围操作
print("\n=== 范围操作 ===")

# 范围（range）是一个不可变的序列类型，常用于循环

# 创建范围
# range(stop)：从0到stop-1
range1 = range(5)  # 0到4
print(f"Range(5): {list(range1)}")

# range(start, stop)：从start到stop-1
range2 = range(1, 11)  # 1到10
print(f"Range(1, 11): {list(range2)}")

# range(start, stop, step)：从start开始，步长为step，直到stop
range3 = range(0, 20, 5)  # 0开始，步长5到20
print(f"Range(0, 20, 5): {list(range3)}")

# 范围特性：
# - 不可变序列
# - 占用内存少，只存储start, stop, step
# - 可以转换为列表：list(range_obj)
# - 常用于for循环

# 7. 字节操作
print("\n=== 字节操作 ===")

# 字节（bytes）是不可变的字节序列，用于处理二进制数据

text_bytes = "Hello".encode('utf-8')  # 字符串编码为字节
print(f"字节: {text_bytes}")
print(f"类型: {type(text_bytes)}")

# 将字节解码为字符串
decoded_text = text_bytes.decode('utf-8')  # 字节解码为字符串
print(f"解码后: {decoded_text}")

# 常见的编码方式：
# - 'utf-8'：最常用的Unicode编码
# - 'ascii'：美国标准信息交换码
# - 'latin-1'：ISO-8859-1编码

print("\n=== 数据类型示例结束 ===")