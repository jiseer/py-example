"""
Python 函数示例
演示了各种函数概念，包括：
- 函数定义和调用
- 参数和参数
- 返回值
- Lambda函数
- 函数装饰器
- 递归函数
- 高阶函数
- 函数注解
- 闭包
- 部分函数
- 生成器函数
- 文档字符串和帮助
"""

# 1. 基本函数定义
print("=== 基本函数定义（BASIC FUNCTION DEFINITIONS）===")

"""
函数的基本概念：
- 使用def关键字定义函数
- 函数名通常使用小写字母和下划线
- 参数可以有默认值
- 使用return语句返回值
- 如果没有return，函数返回None

默认参数：
- 在参数定义时指定默认值
- 调用时可以省略有默认值的参数
- 默认参数在函数定义时计算一次
"""

def greet(name="World"):
    """
    问候函数，带有默认参数
    参数：
        name (str): 要问候的名字，默认为"World"
    返回：
        str: 问候语
    """
    return f"你好, {name}!"

def add(a, b):
    """
    加法函数
    参数：
        a (int/float): 第一个数字
        b (int/float): 第二个数字
    返回：
        int/float: 两数之和
    """
    return a + b

def multiply(a, b):
    """
    乘法函数
    参数：
        a (int/float): 第一个数字
        b (int/float): 第二个数字
    返回：
        int/float: 两数之积
    """
    return a * b

def calculate_area(width, height=1):
    """
    计算面积的函数，带默认高度
    参数：
        width (int/float): 宽度
        height (int/float): 高度，默认为1
    返回：
        int/float: 面积
    """
    return width * height

# 函数调用
print(greet("Alice"))  # 使用实际参数
print(greet())        # 使用默认参数
print(add(5, 7))
print(multiply(4, 8))
print(calculate_area(5))        # 使用默认高度
print(calculate_area(5, 10))    # 使用指定高度

# 2. 位置参数和关键字参数
print("\n=== 位置参数和关键字参数（POSITIONAL AND KEYWORD ARGUMENTS）===")

"""
参数类型：
1. 位置参数（Positional Arguments）：
   - 按顺序传递，不需要指定参数名
   - 调用时必须按照函数定义的顺序

2. 关键字参数（Keyword Arguments）：
   - 使用参数名传递，顺序可以任意
   - 可以跳过有默认值的参数

3. 混合使用：
   - 位置参数必须在关键字参数之前
   - 不能重复传递同一个参数
"""

def describe_person(name, age, city="Unknown"):
    """
    描述一个人的信息
    参数：
        name (str): 姓名（位置参数）
        age (int): 年龄（位置参数）
        city (str): 城市（关键字参数，有默认值）
    返回：
        str: 描述信息
    """
    return f"{name}, {age}岁，来自{city}"

# 位置参数调用：按顺序传递
print(describe_person("Bob", 30, "New York"))

# 关键字参数调用：使用参数名
print(describe_person(name="Charlie", age=25, city="Chicago"))
print(describe_person("David", 40))  # 使用默认的city

# 混合使用：位置参数在前，关键字参数在后
print(describe_person("Eve", age=35, city="Los Angeles"))

# 3. 可变参数（*args 和 **kwargs）
print("\n=== 可变参数（VARIABLE ARGUMENTS）===")

"""
可变参数：
1. *args（星号参数）：
   - 收集多余的位置参数到一个元组
   - args是一个元组，包含所有位置参数

2. **kwargs（双星号参数）：
   - 收集多余的关键字参数到一个字典
   - kwargs是一个字典，键是参数名，值是参数值

3. 混合使用：
   - 必须按照 *args, **kwargs 的顺序
   - 可以与其他参数一起使用
"""

def sum_numbers(*args):
    """
    计算任意数量数字的和
    参数：
        *args: 可变数量的位置参数
    返回：
        int/float: 所有参数的和
    """
    return sum(args)

def print_info(**kwargs):
    """
    打印关键字参数
    参数：
        **kwargs: 可变数量的关键字参数
    """
    for key, value in kwargs.items():
        print(f"{key}: {value}")

def process_data(*args, **kwargs):
    """
    处理位置参数和关键字参数
    参数：
        *args: 位置参数
        **kwargs: 关键字参数
    """
    print("位置参数:", args)
    print("关键字参数:", kwargs)

# 使用 *args
print(f"和: {sum_numbers(1, 2, 3)}")
print(f"和: {sum_numbers(10, 20, 30, 40)}")

# 使用 **kwargs
print("\n打印信息:")
print_info(name="Alice", age=25, city="New York", occupation="Engineer")

print("\n处理数据:")
process_data(1, 2, 3, name="Bob", age=30)

# 4. Lambda函数
print("\n=== Lambda函数（LAMBDA FUNCTIONS）===")

"""
Lambda函数（匿名函数）：
- 使用lambda关键字定义
- 没有函数名
- 可以有多个参数，但只能有一个表达式
- 简短、简洁，适合简单操作
- 常用于函数式编程

Lambda的语法：
lambda 参数列表: 表达式
- 参数列表：一个或多个参数，用逗号分隔
- 表达式：单个表达式，计算并返回结果
"""

# 简单的lambda函数
square = lambda x: x ** 2
print(f"5的平方: {square(5)}")

# 多参数的lambda函数
add = lambda x, y: x + y
print(f"5 + 3 = {add(5, 3)}")

# 在列表推导式中使用lambda
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
squares = list(map(lambda x: x ** 2, numbers))
print(f"原始数字: {numbers}")
print(f"平方数字: {squares}")

# 使用lambda过滤
evens = list(filter(lambda x: x % 2 == 0, numbers))
print(f"偶数: {evens}")

# 使用lambda排序
students = [("Alice", 85), ("Bob", 72), ("Charlie", 91), ("David", 78)]
# 按第二个元素（分数）排序
sorted_students = sorted(students, key=lambda x: x[1])
print(f"按分数排序的学生: {sorted_students}")

"""
Lambda的应用场景：
1. 作为函数参数传递
2. 用于map、filter、sorted等函数
3. 用于简单的转换和过滤
4. 避免定义简单的命名函数
"""

# 5. 函数装饰器
print("\n=== 函数装饰器（FUNCTION DECORATORS）===")

"""
装饰器（Decorators）：
- 用于修改函数行为的函数
- 不改变函数源代码
- 使用@语法糖
- 可以组合多个装饰器

装饰器的原理：
1. 装饰器是一个函数，接受一个函数作为参数
2. 返回一个新的函数（通常是wrapper）
3. 原函数被替换为返回的函数
4. wrapper函数可以添加额外的功能

@语法糖：
@decorator_name
def func():
    pass

等价于：
def func():
    pass
func = decorator_name(func)
"""

def timing_decorator(func):
    """
    测量函数执行时间的装饰器
    参数：
        func: 要装饰的函数
    返回：
        wrapper: 包装函数，添加计时功能
    """
    import time
    def wrapper(*args, **kwargs):
        # 记录开始时间
        start_time = time.time()
        # 调用原始函数
        result = func(*args, **kwargs)
        # 记录结束时间
        end_time = time.time()
        # 打印执行时间
        print(f"{func.__name__} 执行耗时 {end_time - start_time:.4f} 秒")
        # 返回原始函数的结果
        return result
    return wrapper

def logging_decorator(func):
    """
    记录函数调用的装饰器
    参数：
        func: 要装饰的函数
    返回：
        wrapper: 包装函数，添加日志功能
    """
    def wrapper(*args, **kwargs):
        # 记录函数调用信息
        print(f"调用 {func.__name__}，参数: args={args}, kwargs={kwargs}")
        # 调用原始函数
        result = func(*args, **kwargs)
        # 记录返回值
        print(f"{func.__name__} 返回: {result}")
        # 返回原始函数的结果
        return result
    return wrapper

# 应用装饰器（从下到上应用）
@timing_decorator        # 先应用
@logging_decorator      # 后应用
def slow_function():
    """
    一个耗时的函数
    """
    import time
    time.sleep(1)  # 模拟耗时操作
    return "函数执行完成"

@timing_decorator
def fast_function():
    """
    一个快速的函数
    """
    return "快速结果"

# 测试装饰后的函数
print("\n测试装饰后的函数:")
slow_function()
fast_function()

# 自定义参数验证装饰器
def validate_positive(func):
    """
    验证参数为正数的装饰器
    参数：
        func: 要装饰的函数
    返回：
        wrapper: 包装函数，添加验证功能
    """
    def wrapper(*args, **kwargs):
        # 检查所有位置参数
        for arg in args:
            # 如果是数字且小于等于0，抛出异常
            if isinstance(arg, (int, float)) and arg <= 0:
                raise ValueError("所有参数必须是正数")
        # 调用原始函数
        return func(*args, **kwargs)
    return wrapper

# 应用验证装饰器
@validate_positive
def square_number(x):
    """
    计算一个数的平方
    参数：
        x: 要平方的数字
    返回：
        float: 平方结果
    """
    return x ** 2

# 测试带验证的函数
print(f"5的平方: {square_number(5)}")
try:
    # 这会触发验证错误
    square_number(-3)
except ValueError as e:
    print(f"验证错误: {e}")

"""
装饰器的优势：
1. 代码复用：多个函数可以共享相同的装饰器
2. 关注点分离：将核心功能和辅助功能分离
3. 易于维护：修改装饰器可以影响所有被装饰的函数
4. 可读性：装饰器使代码意图更清晰
"""

# 6. 递归函数
print("\n=== 递归函数（RECURSIVE FUNCTIONS）===")

"""
递归函数（Recursive Functions）：
- 函数调用自身的函数
- 包含两个关键部分：
  1. 基本情况（Base Case）：终止递归的条件
  2. 递归情况（Recursive Case）：函数调用自身

递归的优缺点：
优点：
- 代码简洁优雅
- 适合处理分治问题
- 自然映射到数学定义
缺点：
- 可能导致栈溢出
- 性能可能较低
- 调试较困难
"""

def factorial(n):
    """
    计算阶乘（递归实现）
    阶乘定义：n! = n × (n-1) × ... × 1
    基本情况：0! = 1, 1! = 1
    递归情况：n! = n × (n-1)!
    参数：
        n (int): 要计算阶乘的非负整数
    返回：
        int: n的阶乘
    """
    if n <= 1:
        # 基本情况：0! = 1, 1! = 1
        return 1
    # 递归情况：n! = n × (n-1)!
    return n * factorial(n - 1)

def fibonacci(n):
    """
    计算斐波那契数列（递归实现）
    斐波那契定义：F(0) = 0, F(1) = 1, F(n) = F(n-1) + F(n-2)
    参数：
        n (int): 要计算的斐波那契数列位置
    返回：
        int: 第n个斐波那契数
    """
    if n <= 1:
        # 基本情况：F(0) = 0, F(1) = 1
        return n
    # 递归情况：F(n) = F(n-1) + F(n-2)
    return fibonacci(n - 1) + fibonacci(n - 2)

def gcd(a, b):
    """
    计算最大公约数（递归实现）
    使用欧几里得算法
    参数：
        a (int): 第一个数
        b (int): 第二个数
    返回：
        int: a和b的最大公约数
    """
    if b == 0:
        # 基本情况：当b为0时，a就是最大公约数
        return a
    # 递归情况：gcd(a, b) = gcd(b, a % b)
    return gcd(b, a % b)

def countdown(n):
    """
    递归倒计时
    参数：
        n (int): 倒计时的起始数字
    """
    if n <= 0:
        # 基本情况：倒计时结束
        print("发射！")
        return
    # 递归情况：打印当前数字并递归调用
    print(n)
    countdown(n - 1)

# 测试递归函数
print(f"5的阶乘: {factorial(5)}")
print(f"第7个斐波那契数: {fibonacci(7)}")
print(f"48和18的最大公约数: {gcd(48, 18)}")
print("\n倒计时:")
countdown(5)

"""
递归的使用建议：
1. 确保有明确的终止条件
2. 递归调用应该向着终止条件前进
3. 考虑使用记忆化（Memoization）优化性能
4. 对于大问题，考虑迭代实现
"""

# 7. 高阶函数
print("\n=== 高阶函数（HIGHER-ORDER FUNCTIONS）===")

"""
高阶函数（Higher-Order Functions）：
- 接受函数作为参数或返回函数的函数
- 函数式编程的核心概念
- 使代码更简洁、模块化

常见的高阶函数：
1. map：对序列中的每个元素应用函数
2. filter：过滤序列中的元素
3. reduce：将序列中的元素依次应用函数
4. sorted：排序，可以使用key函数
"""

def apply_operation(numbers, operation):
    """
    对每个数字应用操作的高阶函数
    参数：
        numbers (list): 数字列表
        operation (function): 要应用的函数
    返回：
        list: 操作后的结果列表
    """
    return [operation(n) for n in numbers]

def double(x):
    """
    将数字加倍
    参数：
        x (int/float): 输入数字
    返回：
        int/float: 加倍后的数字
    """
    return x * 2

def triple(x):
    """
    将数字乘以3
    参数：
        x (int/float): 输入数字
    返回：
        int/float: 乘以3后的数字
    """
    return x * 3

def is_even(x):
    """
    检查数字是否为偶数
    参数：
        x (int): 要检查的数字
    返回：
        bool: 如果是偶数返回True，否则返回False
    """
    return x % 2 == 0

# 使用apply_operation应用不同的函数
numbers = [1, 2, 3, 4, 5]
doubled = apply_operation(numbers, double)      # 应用double函数
tripled = apply_operation(numbers, triple)      # 应用triple函数
evens = list(filter(is_even, numbers))         # 使用filter

print(f"原始数字: {numbers}")
print(f"加倍后: {doubled}")
print(f"乘以3后: {tripled}")
print(f"偶数: {evens}")

# Python内置的高阶函数：map, filter, reduce
from functools import reduce

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# Map函数：对每个元素应用函数
squared = list(map(lambda x: x ** 2, numbers))
print(f"\n平方数: {squared}")

# Filter函数：过滤符合条件的元素
evens = list(filter(lambda x: x % 2 == 0, numbers))
print(f"偶数: {evens}")

# Reduce函数：依次应用函数，将序列归约为一个值
# 计算总和
sum_total = reduce(lambda x, y: x + y, numbers)
# 计算乘积
product = reduce(lambda x, y: x * y, numbers)
print(f"总和: {sum_total}")
print(f"乘积: {product}")

"""
高阶函数的优势：
1. 代码复用：可以重用相同的函数逻辑
2. 函数组合：可以将简单的函数组合成复杂的功能
3. 声明式编程：关注做什么，而不是怎么做
4. 更少的代码：减少样板代码
"""

# 8. 函数注解
print("\n=== 函数注解（FUNCTION ANNOTATIONS）===")

"""
函数注解（Function Annotations）：
- Python 3.5+ 引入的类型提示功能
- 用于指定参数和返回值的类型
- 不是类型检查器，只是提示信息
- 可以用于IDE提示、文档生成等

注解语法：
- 参数注解：param: type
- 返回值注解：-> type
- 注解存储在函数的__annotations__属性中
"""

def add_with_annotations(a: int, b: int) -> int:
    """
    带类型注解的加法函数
    参数：
        a (int): 第一个整数
        b (int): 第二个整数
    返回：
        int: 两数之和
    """
    return a + b

def greet_with_annotations(name: str, age: int = 25) -> str:
    """
    带类型注解的问候函数
    参数：
        name (str): 姓名（字符串类型）
        age (int): 年龄，默认为25（整数类型）
    返回：
        str: 问候语（字符串类型）
    """
    return f"你好 {name}，你今年{age}岁"

def process_data_with_annotations(data: list) -> dict:
    """
    带类型注解的数据处理函数
    参数：
        data (list): 要处理的数据列表
    返回：
        dict: 包含统计信息的字典
    """
    return {
        'count': len(data),           # 数据个数
        'sum': sum(data),            # 数据总和
        'average': sum(data) / len(data)  # 数据平均值
    }

# 使用带注解的函数
print(add_with_annotations(5, 7))
print(greet_with_annotations("Alice"))
print(process_data_with_annotations([1, 2, 3, 4, 5]))

# 查看函数的注解信息
print("\n函数注解信息:")
print(f"add_with_annotations注解: {add_with_annotations.__annotations__}")
print(f"greet_with_annotations注解: {greet_with_annotations.__annotations__}")

"""
注意事项：
1. 类型注解只是提示，不会强制类型检查
2. 运行时不会验证类型
3. 可以使用typing模块进行更复杂的类型提示
4. 第三方工具如mypy可以进行静态类型检查

常见类型提示：
- int, float, str: 基本类型
- list, dict, tuple: 容器类型
- Optional[T]: 可能为None的类型
- Union[T1, T2]: 多种可能类型
- List[int]: 整数列表
- Dict[str, int]: 字符串键整数值的字典
"""

# 9. 闭包
print("\n=== 闭包（CLOSURES）===")

"""
闭包（Closures）：
- 内部函数引用了外部函数的变量
- 即使外部函数已经返回，内部函数仍然可以访问外部函数的变量
- 用于创建函数工厂和状态保持

闭包的条件：
1. 必须有一个嵌套函数
2. 嵌套函数必须引用外部函数的变量
3. 外部函数必须返回嵌套函数
"""

def make_multiplier(factor):
    """
    创建一个乘法闭包
    参数：
        factor: 乘数
    返回：
        multiplier: 乘法函数
    """
    def multiplier(number):
        # 闭包引用了外部函数的factor变量
        return number * factor
    return multiplier

# 创建乘法函数
double = make_multiplier(2)    # 创建乘以2的函数
triple = make_multiplier(3)    # 创建乘以3的函数

print(f"5的2倍: {double(5)}")
print(f"5的3倍: {triple(5)}")

# 计数器闭包
def make_counter():
    """
    创建一个计数器闭包
    返回：
        increment: 递增函数
    """
    count = 0  # 外部函数的变量
    def increment():
        # 使用nonlocal关键字修改外部变量
        nonlocal count
        count += 1
        return count
    return increment

# 创建计数器
counter = make_counter()
print(f"计数: {counter()}")  # 1
print(f"计数: {counter()}")  # 2
print(f"计数: {counter()}")  # 3

"""
闭包的应用：
1. 函数工厂：创建特定功能的函数
2. 状态保持：保持函数的状态
3. 模块化：将数据和操作封装在一起
4. 回调函数：传递带有状态的函数
"""

# 10. 部分函数
print("\n=== 部分函数（PARTIAL FUNCTIONS）===")

"""
部分函数（Partial Functions）：
- 使用functools.partial创建
- 固定函数的某些参数
- 返回一个新的函数，只需要剩余的参数
- 用于简化函数调用

partial的语法：
partial(func, *args, **kwargs)
"""

from functools import partial

def power(base, exponent):
    """
    计算幂
    参数：
        base: 底数
        exponent: 指数
    返回：
        float: base的exponent次方
    """
    return base ** exponent

# 创建平方函数（固定指数为2）
square = partial(power, exponent=2)
# 创建立方函数（固定指数为3）
cube = partial(power, exponent=3)

print(f"4的平方: {square(4)}")
print(f"4的立方: {cube(4)}")

# 创建以2为底的部分函数
power_of_2 = partial(power, base=2)
print(f"2的5次方: {power_of_2(5)}")

# 11. 生成器函数
print("\n=== 生成器函数（GENERATOR FUNCTIONS）===")

"""
生成器函数（Generator Functions）：
- 使用yield关键字而不是return
- 每次yield返回一个值
- 保存函数的状态，下次调用时从yield之后继续
- 用于惰性计算和大数据处理

生成器的特点：
1. 惰性求值：只在需要时计算
2. 内存效率：不会一次性生成所有值
3. 可迭代：可以使用for循环
4. 状态保持：保存计算状态
"""

def generate_even_numbers(limit):
    """
    生成偶数（生成器函数）
    参数：
        limit (int): 上限
    生成：
        int: 0到limit之间的偶数
    """
    for i in range(limit):
        if i % 2 == 0:
            yield i  # 产生偶数，保存状态

def fibonacci_generator(limit):
    """
    生成斐波那契数列（生成器函数）
    参数：
        limit (int): 最大值限制
    生成：
        int: 斐波那契数列，不超过limit
    """
    a, b = 0, 1
    while a <= limit:
        yield a  # 产生斐波那契数
        a, b = b, a + b  # 更新状态

# 使用生成器函数
evens = generate_even_numbers(10)
print("偶数:", list(evens))

fib_numbers = fibonacci_generator(50)
print("50以内的斐波那契数:", list(fib_numbers))

"""
生成器的优势：
1. 内存高效：不会一次性生成所有数据
2. 惰性计算：按需生成数据
3. 无限序列：可以生成无限的序列
4. 简洁代码：代码更简洁

生成器表达式：
类似于列表推导式，但使用圆括号
(x**2 for x in range(10))  # 生成器表达式
"""

# 12. 函数文档字符串和帮助
print("\n=== 函数文档字符串和帮助（FUNCTION DOCSTRINGS AND HELP）===")

"""
文档字符串（Docstrings）：
- 函数的第一条字符串
- 用于描述函数的功能、参数、返回值等
- 可以通过help()函数查看
- 使用PEP 257规范

文档字符串格式：
1. 单行文档字符串：单行，首字母大写，句号结尾
2. 多行文档字符串：第一行简述，空行，然后详细描述

Google风格文档字符串：
- Args：参数说明
- Returns：返回值说明
- Raises：异常说明
- Example：使用示例
"""

def complex_function(a, b, operation="add"):
    """
    对两个数字执行数学运算。

    参数：
        a (int or float): 第一个数字
        b (int or float): 第二个数字
        operation (str): 要执行的操作（'add'、'subtract'、'multiply'、'divide'）

    返回：
        int or float: 运算结果

    异常：
        ValueError: 如果操作不支持或除数为零
    """
    if operation == "add":
        return a + b
    elif operation == "subtract":
        return a - b
    elif operation == "multiply":
        return a * b
    elif operation == "divide":
        if b == 0:
            raise ValueError("不能除以零")
        return a / b
    else:
        raise ValueError(f"不支持的操作: {operation}")

# 显示帮助信息
print("complex_function的帮助信息:")
help(complex_function)

# 测试函数
print(f"5 + 3 = {complex_function(5, 3)}")
print(f"10 - 4 = {complex_function(10, 4, 'subtract')}")
print(f"6 * 7 = {complex_function(6, 7, 'multiply')}")

"""
文档字符串的最佳实践：
1. 第一行是简短描述
2. 使用一致的格式（Google、NumPy或Sphinx）
3. 描述参数和返回值
4. 包含使用示例
5. 保持更新
6. 使用英文编写（除非项目约定用中文）

help()函数：
- 显示函数的文档字符串
- 包括函数签名、文档字符串等
- 用于交互式编程
"""

print("\n=== 函数示例结束 ===")