"""
Python 基础示例
本文件演示了Python的基本概念，包括：
- 变量和数据类型
- 基本运算符
- 控制流程（if/else、循环）
- 基础函数
"""

# 1. 变量和数据类型
print("=== 变量和数据类型 ===")

# 整数类型（Integer）
age = 25  # 定义年龄变量
print(f"年龄 (整数): {age}")

# 字符串类型（String）
name = "Alice"  # 定义姓名变量
print(f"姓名 (字符串): {name}")

# 浮点数类型（Float）
height = 5.6  # 定义身高变量
print(f"身高 (浮点数): {height}")

# 布尔类型（Boolean）
is_student = True  # 定义是否是学生的变量
print(f"是否是学生 (布尔值): {is_student}")

# 列表类型（List，可变）
fruits = ["apple", "banana", "cherry"]  # 定义水果列表
print(f"水果列表: {fruits}")

# 元组类型（Tuple，不可变）
coordinates = (10, 20)  # 定义坐标元组
print(f"坐标元组: {coordinates}")

# 字典类型（Dictionary，键值对）
person = {"name": "Bob", "age": 30, "city": "New York"}  # 定义人物字典
print(f"人物字典: {person}")

# 集合类型（Set，唯一元素）
unique_numbers = {1, 2, 3, 4, 5, 1, 2}  # 定义唯一数字集合（自动去重）
print(f"唯一数字集合: {unique_numbers}")

# 2. 基本运算符
print("\n=== 基本运算符 ===")

# 算术运算符（Arithmetic operators）
a = 10  # 被除数
b = 3   # 除数
print(f"加法: {a} + {b} = {a + b}")  # 相加
print(f"减法: {a} - {b} = {a - b}")  # 相减
print(f"乘法: {a} * {b} = {a * b}")  # 相乘
print(f"除法: {a} / {b} = {a / b}")  # 浮点除法
print(f"整除: {a} // {b} = {a // b}")  # 向下取整除法
print(f"取模: {a} % {b} = {a % b}")  # 取余数
print(f"幂运算: {a} ** {b} = {a ** b}")  # a的b次方

# 比较运算符（Comparison operators）
print(f"\n比较运算符:")
print(f"{a} > {b}: {a > b}")    # 大于
print(f"{a} < {b}: {a < b}")    # 小于
print(f"{a} == {b}: {a == b}")  # 等于
print(f"{a} != {b}: {a != b}")  # 不等于

# 逻辑运算符（Logical operators）
x = True  # 逻辑真
y = False  # 逻辑假
print(f"\n逻辑运算符:")
print(f"x and y: {x and y}")  # 与：两者都为真才为真
print(f"x or y: {x or y}")   # 或：至少一个为真即为真
print(f"not x: {not x}")     # 非：取反

# 3. 控制流程
print("\n=== 控制流程 ===")

# If-else 语句条件判断
grade = 85  # 定义分数
if grade >= 90:
    print("成绩等级: A")  # 90分以上
elif grade >= 80:
    print("成绩等级: B")  # 80-89分
elif grade >= 70:
    print("成绩等级: C")  # 70-79分
elif grade >= 60:
    print("成绩等级: D")  # 60-69分
else:
    print("成绩等级: F")  # 60分以下

# For 循环 - 计数
print("\nFor循环 - 计数:")
for i in range(5):  # 生成0到4的数字
    print(f"计数: {i}")

print("\nFor循环 - 遍历列表:")
for fruit in fruits:  # 遍历水果列表
    print(f"水果: {fruit}")

# While 循环 - 倒计时
print("\nWhile循环 - 倒计时:")
count = 5  # 初始计数值
while count > 0:  # 当count大于0时继续循环
    print(f"倒计时: {count}")
    count -= 1  # 每次减1

# 4. 基础函数
print("\n=== 基础函数 ===")

def greet(name):
    """
    根据姓名问候人
    参数:
        name (str): 人的姓名
    返回:
        str: 包含姓名的问候语
    """
    return f"你好, {name}!"  # 返回问候语

def add_numbers(a, b):
    """
    将两个数字相加
    参数:
        a (int/float): 第一个数字
        b (int/float): 第二个数字
    返回:
        int/float: 两数之和
    """
    return a + b  # 返回两数之和

def is_even(number):
    """
    检查一个数字是否为偶数
    参数:
        number (int): 要检查的数字
    返回:
        bool: 如果是偶数返回True，否则返回False
    """
    return number % 2 == 0  # 返回True或False

# 使用函数
print(greet("Charlie"))  # 调用问候函数
print(f"5 + 7 = {add_numbers(5, 7)}")  # 调用加法函数
print(f"4是偶数吗? {is_even(4)}")  # 调用判断偶数函数
print(f"7是偶数吗? {is_even(7)}")  # 调用判断偶数函数

# 5. 列表推导式
print("\n=== 列表推导式 ===")

# 创建数字的平方
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]  # 原始数字列表
squares = [x**2 for x in numbers]  # 推导式生成平方列表
print(f"原始数字: {numbers}")
print(f"平方数字: {squares}")

# 过滤偶数
even_numbers = [x for x in numbers if x % 2 == 0]  # 过滤出偶数
print(f"偶数列表: {even_numbers}")

# 6. Lambda 函数
print("\n=== Lambda 函数 ===")

# 使用lambda进行快速运算
multiply = lambda x, y: x * y  # 定义lambda函数：x乘以y
print(f"5 * 8 = {multiply(5, 8)}")  # 调用lambda函数

# 使用lambda排序
students = [("Alice", 85), ("Bob", 72), ("Charlie", 91)]  # 学生列表（姓名，分数）
sorted_students = sorted(students, key=lambda x: x[1])  # 按分数排序
print(f"按分数排序: {sorted_students}")  # 显示排序结果

print("\n=== 基础示例结束 ===")