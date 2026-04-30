"""
Python 模块示例
演示模块创建、导入和最佳实践
"""

import sys
import os
from datetime import datetime
import json
import math
import random

# 1. 模块导入基础
print("=== 模块导入基础 ===")

# 导入内置模块
print(f"Python版本: {sys.version}")
print(f"当前工作目录: {os.getcwd()}")
print(f"当前时间: {datetime.now()}")
print(f"16的平方根: {math.sqrt(16)}")
print(f"随机数: {random.random()}")

# 2. 创建自定义模块
print("\n=== 创建自定义模块 ===")

# 创建一个自定义模块 (math_operations.py)
math_operations_code = '''
"""数学运算模块"""

PI = 3.14159

def add(a, b):
    """加法运算：将两个数相加"""
    return a + b

def subtract(a, b):
    """减法运算：用第一个数减去第二个数"""
    return a - b

def multiply(a, b):
    """乘法运算：将两个数相乘"""
    return a * b

def divide(a, b):
    """除法运算：第一个数除以第二个数
    如果除数为零会抛出ValueError异常"""
    if b == 0:
        raise ValueError("不能除以零")
    return a / b

def circle_area(radius):
    """计算圆的面积
    参数：radius - 圆的半径
    返回：圆的面积"""
    return PI * radius ** 2

def circle_circumference(radius):
    """计算圆的周长
    参数：radius - 圆的半径
    返回：圆的周长"""
    return 2 * PI * radius
'''

# 写入模块文件
with open("math_operations.py", "w") as f:
    f.write(math_operations_code)

print("创建了math_operations.py模块")

# 导入并使用自定义模块
from math_operations import add, subtract, multiply, divide, circle_area

print(f"5 + 3 = {add(5, 3)}")
print(f"10 - 4 = {subtract(10, 4)}")
print(f"6 * 7 = {multiply(6, 7)}")
print(f"20 / 5 = {divide(20, 5)}")
print(f"圆的面积 (r=5): {circle_area(5)}")

# 3. 模块搜索路径
print("\n=== 模块搜索路径 ===")

print("Python搜索路径:")
for i, path in enumerate(sys.path):
    print(f"{i+1}. {path}")

# 将当前目录添加到路径
if '.' not in sys.path:
    sys.path.insert(0, '.')

# 4. 包结构
print("\n=== 包结构 ===")

# 创建包目录
os.makedirs("my_package", exist_ok=True)

# 创建包初始化文件
with open("my_package/__init__.py", "w") as f:
    f.write('"""我的包"""')

# 创建工具模块
utilities_code = '''"""工具模块"""

import datetime

def get_timestamp():
    """获取当前时间戳"""
    return datetime.datetime.now().isoformat()

def format_currency(amount):
    """将金额格式化为货币格式"""
    return f"${amount:,.2f}"

def format_percentage(value, total):
    """将值格式化为百分比
    参数：value - 值
          total - 总数
    返回：百分比字符串"""
    if total == 0:
        return "0.00%"
    return f"{(value / total) * 100:.2f}%"
'''

with open("my_package/utilities.py", "w") as f:
    f.write(utilities_code)

# 创建数据处理模块
data_code = '''"""数据处理模块"""

def process_data(data):
    """处理数据：计算计数、总和和平均值
    参数：data - 数据列表
    返回：包含统计信息的字典"""
    return {
        "count": len(data),
        "sum": sum(data),
        "average": sum(data) / len(data) if data else 0
    }

def filter_positive(data):
    """过滤正数
    参数：data - 数据列表
    返回：只包含正数的列表"""
    return [x for x in data if x > 0]

def filter_negative(data):
    """过滤负数
    参数：data - 数据列表
    返回：只包含负数的列表"""
    return [x for x in data if x < 0]
'''

with open("my_package/data.py", "w") as f:
    f.write(data_code)

print("创建了my_package包，包含utilities.py和data.py")

# 从包中导入模块
from my_package.utilities import get_timestamp, format_currency, format_percentage
from my_package.data import process_data, filter_positive, filter_negative

print(f"当前时间戳: {get_timestamp()}")
print(f"格式化货币: {format_currency(1234.56)}")
print(f"百分比: {format_percentage(75, 100)}")

sample_data = [-5, -2, 0, 3, 7, -1, 4]
print(f"原始数据: {sample_data}")
print(f"正数数据: {filter_positive(sample_data)}")
print(f"负数数据: {filter_negative(sample_data)}")
print(f"处理后的数据: {process_data(sample_data)}")

# 5. 相对导入
print("\n=== 相对导入 ===")

# 创建子包
os.makedirs("my_package/subpackage", exist_ok=True)
with open("my_package/subpackage/__init__.py", "w") as f:
    f.write('"""子包"""')

# 创建子包模块
submodule_code = '''"""子包模块"""

def advanced_operation(data):
    """高级数据处理
    参数：data - 数据列表
    返回：处理后的数据列表，正数平方，负数取绝对值"""
    result = []
    for item in data:
        if item > 0:
            result.append(item ** 2)
        else:
            result.append(abs(item))
    return result

def get_statistics(data):
    """获取基本统计信息
    参数：data - 数据列表
    返回：包含最小值、最大值、平均值的字典"""
    if not data:
        return {"min": 0, "max": 0, "mean": 0}
    return {
        "min": min(data),
        "max": max(data),
        "mean": sum(data) / len(data)
    }
'''

with open("my_package/submodule.py", "w") as f:
    f.write(submodule_code)

# 测试相对导入（这在子包模块中使用）
print("相对导入示例（注释掉 - 仅作参考）:")
print("# from ..utilities import get_timestamp")
print("# from ..data import process_data")

# 6. 模块属性
print("\n=== 模块属性 ===")

import inspect

# 显示模块属性
print("数学运算模块属性:")
for name in dir(math_operations):
    if not name.startswith('_'):
        print(f"  {name}: {getattr(math_operations, name)}")

# 获取模块信息
print(f"\n数学运算模块文件: {math_operations.__file__}")
print(f"数学运算模块名称: {math_operations.__name__}")
print(f"数学运算包名: {math_operations.__package__}")

# 7. 模块重新加载
print("\n=== 模块重新加载 ===")

import importlib
import math_operations

# 原始函数
print(f"原始加法函数: {math_operations.add(5, 3)}")

# 修改模块
math_operations_code_modified = math_operations_code.replace(
    'def add(a, b):',
    'def add(a, b):\n    """增强版加法函数"""'
).replace(
    'return a + b',
    'print("调用增强版加法函数")\n    return a + b'
)

with open("math_operations.py", "w") as f:
    f.write(math_operations_code_modified)

# 重新加载模块
math_operations = importlib.reload(math_operations)
print(f"重新加载后的加法函数: {math_operations.add(5, 3)}")

# 8. 命名空间包
print("\n=== 命名空间包 ===")

# 创建命名空间包结构
os.makedirs("namespace_package", exist_ok=True)
os.makedirs("namespace_package_alpha", exist_ok=True)

with open("namespace_package_alpha/__init__.py", "w") as f:
    f.write('"""命名空间包Alpha"""\nprint("Alpha包已加载")')

with open("namespace_package_alpha/module_alpha.py", "w") as f:
    f.write('''"""Alpha模块"""
def alpha_function():
    return "来自Alpha的问候！"
''')

# 添加到sys.path以演示命名空间包
namespace_path = os.path.abspath("namespace_package_alpha")
if namespace_path not in sys.path:
    sys.path.insert(0, namespace_path)

# 从命名空间包导入
try:
    from namespace_package_alpha.module_alpha import alpha_function
    print(f"Alpha函数: {alpha_function()}")
except ImportError as e:
    print(f"命名空间包导入失败: {e}")

# 9. 模块配置
print("\n=== 模块配置 ===")

# 创建配置模块
config_code = '''"""配置模块"""

# 数据库配置
DB_CONFIG = {
    "host": "localhost",
    "port": 5432,
    "database": "myapp",
    "user": "admin",
    "password": "secret"
}

# 应用程序配置
APP_CONFIG = {
    "debug": True,
    "host": "0.0.0.0",
    "port": 8000,
    "secret_key": "your-secret-key-here",
    "allowed_hosts": ["localhost", "127.0.0.1"]
}

# 日志配置
LOGGING_CONFIG = {
    "level": "INFO",
    "file": "app.log",
    "format": "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
}
'''

with open("config.py", "w") as f:
    f.write(config_code)

# 导入配置
from config import DB_CONFIG, APP_CONFIG, LOGGING_CONFIG

print("数据库配置:")
for key, value in DB_CONFIG.items():
    print(f"  {key}: {value}")

print("\n应用程序配置:")
for key, value in APP_CONFIG.items():
    print(f"  {key}: {value}")

# 10. 模块设计模式
print("\n=== 模块设计模式 ===")

# 命令模式
class Command:
    """抽象命令类"""
    def execute(self):
        raise NotImplementedError

class AddCommand(Command):
    def __init__(self, a, b):
        self.a = a
        self.b = b

    def execute(self):
        """执行加法命令"""
        return self.a + self.b

class SubtractCommand(Command):
    def __init__(self, a, b):
        self.a = a
        self.b = b

    def execute(self):
        """执行减法命令"""
        return self.a - self.b

class Calculator:
    def __init__(self):
        self.history = []

    def execute_command(self, command):
        """执行命令并记录历史"""
        result = command.execute()
        self.history.append(command)
        return result

# 使用命令模式
calculator = Calculator()
add_cmd = AddCommand(5, 3)
subtract_cmd = SubtractCommand(10, 4)

result1 = calculator.execute_command(add_cmd)
result2 = calculator.execute_command(subtract_cmd)

print(f"命令模式结果 1: {result1}")
print(f"命令模式结果 2: {result2}")

# 观察者模式
class Subject:
    """主题类，可以被观察"""
    def __init__(self):
        self._observers = []

    def attach(self, observer):
        """添加观察者"""
        self._observers.append(observer)

    def detach(self, observer):
        """移除观察者"""
        self._observers.remove(observer)

    def notify(self, message):
        """通知所有观察者"""
        for observer in self._observers:
            observer.update(message)

class Observer:
    """观察者类"""
    def update(self, message):
        """接收更新消息"""
        print(f"观察者收到: {message}")

# 使用观察者模式
subject = Subject()
observer1 = Observer()
observer2 = Observer()

subject.attach(observer1)
subject.attach(observer2)

subject.notify("来自主题的问候！")

# 11. 模块测试
print("\n=== 模块测试 ===")

def test_math_operations():
    """测试数学运算模块"""
    tests = [
        (math_operations.add, (5, 3), 8),
        (math_operations.subtract, (10, 4), 6),
        (math_operations.multiply, (6, 7), 42),
        (math_operations.divide, (20, 5), 4.0),
        (math_operations.circle_area, (3), math_operations.PI * 9)
    ]

    for func, args, expected in tests:
        result = func(*args)
        print(f"{func.__name__}{args} = {result} (期望: {expected})")

test_math_operations()

# 12. 模块清理
print("\n=== 模块清理 ===")

# 清理测试文件
import shutil

try:
    if os.path.exists("math_operations.py"):
        os.remove("math_operations.py")
    if os.path.exists("config.py"):
        os.remove("config.py")
    if os.path.exists("my_package"):
        shutil.rmtree("my_package")
    if os.path.exists("namespace_package_alpha"):
        shutil.rmtree("namespace_package_alpha")
    print("清理了测试文件")
except Exception as e:
    print(f"清理错误: {e}")

print("\n=== 模块示例结束 ===")