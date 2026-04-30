"""
Python 异常处理示例
演示了各种异常处理技术，包括：
- 基本的try-except块
- 多种异常处理
- 自定义异常
- 异常链
- 带异常的上下文管理器
- 异常日志记录
- 最佳实践
- 断言vs异常
"""

import os
import json
from pathlib import Path

# 1. 基本异常处理
print("=== 基本异常处理（BASIC EXCEPTION HANDLING）===")

"""
异常处理的基本结构：
try:
    # 可能抛出异常的代码
    code that might raise exceptions
except SpecificException:
    # 处理特定异常的代码
    code to handle specific exception
except AnotherException:
    # 处理另一种异常的代码
    code to handle another exception
except Exception as e:
    # 处理所有其他异常的代码
    code to handle all other exceptions
"""

def divide_numbers(a, b):
    """
    基本除法运算，带有异常处理
    参数：
        a: 被除数
        b: 除数
    返回：
        float: 除法结果，出错返回None
    """
    try:
        # 尝试执行除法运算
        result = a / b
        return result
    except ZeroDivisionError:
        # 处理除零错误
        print("错误：不能除以零！")
        return None
    except TypeError:
        # 处理类型错误（比如除以字符串）
        print("错误：两个参数都必须是数字！")
        return None
    except Exception as e:
        # 处理所有其他未预期的异常
        print(f"意外错误：{e}")
        return None

# Test division
print(f"10 / 2 = {divide_numbers(10, 2)}")
print(f"10 / 0 = {divide_numbers(10, 0)}")
print(f"10 / 'a' = {divide_numbers(10, 'a')}")

# 2. 多种异常处理
print("\n=== 多种异常处理（MULTIPLE EXCEPTION HANDLING）===")

"""
多种异常处理的好处：
1. 针对不同错误类型采取不同的处理策略
2. 提供更精确的错误信息
3. 避免笼统的异常处理掩盖具体问题
4. 更好的代码可维护性

with语句（上下文管理器）：
- 自动处理资源的分配和释放
- 即使发生异常也会正确关闭文件
- 代码更简洁、安全
"""

def process_file(filename):
    """
    处理文件，处理多种异常类型
    参数：
        filename (str): 要处理的文件名
    返回：
        str: 文件内容的大写形式，出错返回None
    """
    try:
        # 使用with语句自动管理文件资源
        with open(filename, 'r') as f:
            content = f.read()
            return content.upper()
    except FileNotFoundError:
        # 文件不存在错误
        print(f"错误：文件 '{filename}' 不存在")
    except PermissionError:
        # 权限错误
        print(f"错误：没有权限访问文件 '{filename}'")
    except UnicodeDecodeError:
        # 编码错误（文件包含无效字符）
        print(f"错误：文件 '{filename}' 包含无效字符")
    except Exception as e:
        # 处理所有其他未预期的异常
        print(f"意外错误：{e}")
    return None

# Test file processing (create a test file first)
with open("test.txt", "w") as f:
    f.write("Hello, World!")

print(process_file("test.txt"))
print(process_file("nonexistent.txt"))
print(process_file("/root/protected_file.txt"))  # Will cause permission error

# 3. 自定义异常
print("\n=== 自定义异常（CUSTOM EXCEPTIONS）===")

"""
自定义异常的好处：
1. 提供更有意义的错误信息
2. 可以创建特定领域的异常类型
3. 使错误处理更加清晰和精确
4. 便于调试和维护

自定义异常的创建：
- 继承自Exception基类
- 可以添加自定义属性和方法
- 可以自定义初始化方法
"""

class InvalidAgeError(Exception):
    """
    自定义异常：无效年龄错误
    用于年龄验证失败时抛出
    """
    pass

class NegativeValueError(Exception):
    """
    自定义异常：负值错误
    用于处理不允许负值的场景
    """
    def __init__(self, value, message="Value cannot be negative"):
        """
        自定义异常的构造方法
        参数：
            value: 导致错误的值
            message: 错误消息
        """
        self.value = value
        self.message = message
        super().__init__(self.message)

def validate_age(age):
    """
    验证年龄，使用自定义异常
    参数：
        age (int): 要验证的年龄
    返回：
        bool: 年龄有效返回True，否则返回False
    """
    try:
        if age < 0:
            # 抛出自定义异常
            raise InvalidAgeError("年龄不能为负数")
        if age > 120:
            # 抛出自定义异常
            raise InvalidAgeError("年龄看起来不现实")
        return True
    except InvalidAgeError as e:
        # 捕获并处理自定义异常
        print(f"年龄验证错误：{e}")
        return False

def process_positive_number(number):
    """
    处理正数，使用自定义异常
    参数：
        number: 要处理的数字
    返回：
        float: 处理后的结果，出错返回None
    """
    try:
        if number < 0:
            # 抛出自定义异常，包含自定义错误信息
            raise NegativeValueError(number, f"不允许的负值：{number}")
        return number * 2
    except NegativeValueError as e:
        # 捕获并处理自定义异常
        print(f"处理错误：{e}")
        return None

# Test custom exceptions
print(validate_age(25))
print(validate_age(-5))
print(validate_age(150))

print(f"Processing 10: {process_positive_number(10)}")
print(f"Processing -5: {process_positive_number(-5)}")

# 4. 异常链（Exception Chaining）
print("\n=== 异常链（EXCEPTION CHAINING）===")

"""
异常链（Exception Chaining）：
- 使用 raise ... from ... 语法
- 保留了原始异常的信息
- 提供了完整的错误堆栈跟踪
- 便于调试和错误追踪

从异常（Chained Exception）：
- __cause__ 属性：指向原始异常
- __context__ 属性：自动设置的上下文异常
- __suppress_context__：抑制上下文异常
"""

def load_config(filename):
    """
    加载JSON配置文件，使用异常链
    参数：
        filename (str): 配置文件名
    返回：
        dict: 配置字典，出错返回None
    """
    try:
        # 内层try块：处理文件读取和JSON解析
        try:
            with open(filename, 'r') as f:
                config = json.load(f)
        except FileNotFoundError as e:
            # 抛出新的异常，并链接到原始异常
            raise FileNotFoundError(f"配置文件未找到：{filename}") from e
        except json.JSONDecodeError as e:
            # 抛出新的异常，并链接到原始异常
            raise ValueError(f"配置文件 {filename} 包含无效的JSON格式") from e
        except Exception as e:
            # 抛出新的异常，并链接到原始异常
            raise RuntimeError(f"加载配置时发生意外错误") from e

        # 验证配置结构
        if 'database' not in config:
            raise ValueError("配置缺少'database'部分")

        return config

    except Exception as e:
        # 捕获并显示所有异常
        print(f"加载配置失败：{e}")
        if e.__cause__:
            # 显示原始异常（异常链）
            print(f"原因：{e.__cause__}")
        return None

# Test config loading
# Create a sample config
config_data = {"database": {"host": "localhost", "port": 5432}}
with open("config.json", "w") as f:
    json.dump(config_data, f)

# Load valid config
print("Loading valid config:")
load_config("config.json")

# Load invalid config (will cause error)
print("\nLoading invalid config:")
load_config("nonexistent.json")

# 5. Finally块
print("\n=== Finally块（FINALLY BLOCK）===")

"""
Finally块的特点：
- 无论是否发生异常都会执行
- 通常用于资源清理（关闭文件、数据库连接等）
- 在return语句之前执行
- 不能有return语句（除非在异常处理中）

finally块的执行顺序：
1. 如果try块没有异常：执行try块 → 执行finally块 → 继续执行
2. 如果try块有异常：执行try块直到异常处 → 执行except块 → 执行finally块 → 继续执行
3. 如果finally块中有return：会覆盖try/except中的return
"""

def process_with_finally(filename):
    """
    处理文件，使用finally块
    参数：
        filename (str): 要处理的文件名
    返回：
        int: 文件内容长度，文件不存在返回-1
    """
    f = None  # 初始化文件对象为None
    try:
        # 尝试打开文件
        f = open(filename, 'r')
        content = f.read()
        return len(content)  # 返回文件内容长度
    except FileNotFoundError:
        # 处理文件不存在异常
        print("文件不存在")
        return -1
    finally:
        # 无论是否发生异常都会执行
        if f:
            f.close()  # 确保文件被关闭
            print("在finally块中关闭文件")

# Test with finally
with open("test.txt", "w") as f:
    f.write("Hello")

print(f"File length: {process_with_finally('test.txt')}")
print(f"File length: {process_with_finally('nonexistent.txt')}")

# 6. 抛出异常（Raising Exceptions）
print("\n=== 抛出异常（RAISING EXCEPTIONS）===")

"""
抛出异常（Raise Exceptions）：
- 使用raise语句主动抛出异常
- 用于在条件不满足时中断程序流程
- 可以抛出内置异常或自定义异常
- 便于函数调用者处理错误情况

raise语法：
- raise Exception("错误消息")
- raise ValueError(f"无效值：{value}")
- raise from original_exception  # 异常链
"""

def validate_email(email):
    """
    验证电子邮件格式
    参数：
        email (str): 要验证的电子邮件地址
    抛出：
        ValueError: 当邮件格式无效或过长时
    返回：
        bool: 邮件格式有效返回True
    """
    if '@' not in email or '.' not in email:
        # 抛出异常，包含具体的错误信息
        raise ValueError(f"无效的电子邮件格式：{email}")
    if len(email) > 100:
        # 抛出异常，包含具体的错误信息
        raise ValueError(f"电子邮件过长：{email}")
    return True

def register_user(username, email):
    """
    注册用户，包含验证逻辑
    参数：
        username (str): 用户名
        email (str): 电子邮件地址
    返回：
        bool: 注册成功返回True，失败返回False
    """
    try:
        # 验证用户名
        if not username:
            raise ValueError("用户名不能为空")
        # 验证电子邮件
        if not email:
            raise ValueError("电子邮件不能为空")
        # 验证电子邮件格式
        validate_email(email)
        # 所有验证通过，注册成功
        print(f"用户 {username} 注册成功，邮箱：{email}")
        return True
    except ValueError as e:
        # 捕获并处理验证错误
        print(f"注册失败：{e}")
        return False

# Test user registration
register_user("alice", "alice@example.com")
register_user("bob", "bob@example")
register_user("", "charlie@example.com")

# 7. 带异常的上下文管理器
print("\n=== 带异常的上下文管理器（CONTEXT MANAGERS WITH EXCEPTIONS）===")

"""
上下文管理器（Context Managers）：
- 实现了__enter__和__exit__方法的类
- 使用with语句自动管理资源
- 确保资源正确释放（即使发生异常）
- 代码更简洁、安全

__enter__方法：
- 进入上下文时调用
- 返回资源对象
- 可以设置资源状态

__exit__方法：
- 退出上下文时调用
- 参数：exc_type, exc_val, exc_tb（异常信息）
- 返回True抑制异常，False不抑制异常
"""

class DatabaseConnection:
    """
    数据库连接上下文管理器
    自动管理数据库连接的建立和关闭
    """
    def __init__(self, db_name):
        """
        初始化数据库连接
        参数：
            db_name (str): 数据库名称
        """
        self.db_name = db_name
        self.connection = None

    def __enter__(self):
        """
        进入上下文时调用
        建立数据库连接
        返回连接对象
        """
        print(f"连接数据库：{self.db_name}")
        self.connection = f"连接到 {self.db_name}"
        return self.connection

    def __exit__(self, exc_type, exc_val, exc_tb):
        """
        退出上下文时调用
        关闭数据库连接
        处理可能发生的异常
        返回True表示抑制异常
        """
        print("关闭数据库连接")
        if exc_type:
            # 如果有异常发生，打印异常信息
            print(f"发生异常：{exc_type} - {exc_val}")
        return True  # 抑制异常，不向上传播

class FileManager:
    """
    文件管理器上下文管理器
    自动管理文件的打开和关闭
    """
    def __init__(self, filename, mode):
        """
        初始化文件管理器
        参数：
            filename (str): 文件名
            mode (str): 文件打开模式
        """
        self.filename = filename
        self.mode = mode
        self.file = None

    def __enter__(self):
        """
        进入上下文时调用
        尝试打开文件
        返回文件对象
        """
        try:
            self.file = open(self.filename, self.mode)
            return self.file
        except IOError as e:
            # 打开文件失败时打印错误并重新抛出
            print(f"打开文件失败：{e}")
            raise

    def __exit__(self, exc_type, exc_val, exc_tb):
        """
        退出上下文时调用
        关闭文件
        处理可能发生的异常
        返回False表示不抑制异常
        """
        if self.file:
            self.file.close()
        if exc_type:
            # 如果有异常发生，打印异常信息
            print(f"文件处理错误：{exc_type} - {exc_val}")
        return False  # 不抑制异常，让它向上传播

# Test context managers
print("Testing database connection:")
with DatabaseConnection("mydb") as conn:
    print(f"Using connection: {conn}")
    # Simulate an error
    raise ValueError("Something went wrong in database")

print("\nTesting file manager:")
try:
    with FileManager("test.txt", "r") as f:
        content = f.read()
        print(f"File content: {content}")
        raise RuntimeError("Processing error")
except RuntimeError:
    print("Caught processing error")

# 8. 异常日志记录
print("\n=== 异常日志记录（LOGGING EXCEPTIONS）===")

"""
日志记录（Logging）：
- 系统化的记录程序运行信息
- 用于调试、监控和审计
- 可以配置不同的日志级别
- 支持输出到文件、控制台、网络等

日志级别（从低到高）：
- DEBUG：调试信息
- INFO：一般信息
- WARNING：警告信息
- ERROR：错误信息
- CRITICAL：严重错误

logging模块功能：
- 基本配置：logging.basicConfig()
- 获取logger：logging.getLogger()
- 记录日志：logger.debug(), logger.info(), logger.warning(), logger.error(), logger.critical()
"""

import logging

# 配置日志记录
logging.basicConfig(
    level=logging.ERROR,  # 只记录ERROR及以上级别的日志
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',  # 日志格式
    filename='error.log'  # 日志文件名
)

# 获取当前模块的logger
logger = logging.getLogger(__name__)

def risky_operation(x):
    """
    可能失败的冒险操作
    参数：
        x: 操作参数
    返回：
        float: 操作结果，出错返回None
    """
    try:
        if x == 0:
            # 除零错误
            raise ZeroDivisionError("不能除以零")
        if x < 0:
            # 负值错误
            raise ValueError("不允许负值")
        # 正常计算
        return 100 / x
    except Exception as e:
        # 记录错误日志
        logger.error(f"risky_operation操作中发生错误，x={x}：{e}")
        return None

# Test risky operations
print("Testing risky operations:")
print(f"Result: {risky_operation(10)}")
print(f"Result: {risky_operation(0)}")
print(f"Result: {risky_operation(-5)}")

# Read error log
print("\nError log contents:")
if os.path.exists("error.log"):
    with open("error.log", "r") as f:
        print(f.read())

# 9. 异常处理最佳实践
print("\n=== 异常处理最佳实践（EXCEPTION BEST PRACTICES）===")

"""
异常处理最佳实践：
1. 具体化异常：捕获具体的异常类型，而不是笼统的Exception
2. 记录异常：使用日志记录系统记录错误信息
3. 提供有意义的错误消息：让调用者清楚知道发生了什么
4. 不要过度使用异常：异常应该用于异常情况，不是控制流程
5. 不要捕获所有异常：避免隐藏未预期的错误
6. 正确使用finally：确保资源被正确清理
7. 考虑使用上下文管理器：自动管理资源
8. 自定义异常：创建有意义的自定义异常类型
"""

def best_practice_example(data):
    """
    演示异常处理最佳实践的示例
    参数：
        data: 要处理的数据
    返回：
        处理后的结果，出错返回None
    """
    # 1. 具体化异常：捕获特定的异常类型
    try:
        result = json.loads(data)
    except json.JSONDecodeError as e:
        # 只捕获JSON解析错误，而不是所有Exception
        print(f"无效的JSON格式：{e}")
        return None
    except TypeError as e:
        # 只捕获类型错误
        print(f"类型错误：{e}")
        return None

    # 2. 记录异常：使用日志系统记录错误
    try:
        # 可能失败的操作
        processed = result.get("value", 0) * 2
    except AttributeError as e:
        # 捕获属性错误（比如result不是字典）
        print(f"数据结构错误：{e}")
        # 记录到日志文件
        logger.error(f"best_practice_example中发生属性错误：{e}")
        return None

    # 3. 提供有意义的错误消息：验证数据并提供清晰的反馈
    if not result:
        print("没有提供数据")
        return None

    return processed

# Test best practices
test_data = '{"value": 10}'
best_practice_example(test_data)
best_practice_example("invalid json")
best_practice_example(None)

# 10. 断言 vs 异常
print("\n=== 断言 vs 异常（ASSERTION VS EXCEPTION）===")

"""
断言（Assertions）：
- 用于调试和开发阶段的���件检查
- 使用assert语句
- 在生产环境中可以被禁用（使用-O优化标志）
- 用于检查不应该发生的情况
- 不应该用于处理用户输入或预期的错误

异常（Exceptions）：
- 用于处理运行时错误
- 使用raise语句抛出
- 在生产环境中也会执行
- 用于处理用户输入、文件不存在等预期的错误情况
- 可以被捕获和处理

使用场景：
- 断言：检查程序内部逻辑错误
- 异常：处理外部因素导致的错误
"""

def validate_positive_number(number):
    """
    使用断言验证正数
    参数：
        number: 要验证的数字
    断言失败时抛出AssertionError
    返回：
        bool: 验证通过返回True
    """
    assert number > 0, f"数字必须是正数，得到：{number}"
    return True

def validate_positive_number_exception(number):
    """
    使用异常验证正数
    参数：
        number: 要验证的数字
    验证失败时抛出ValueError
    返回：
        bool: 验证通过返回True
    """
    if number <= 0:
        raise ValueError(f"数字必须是正数，得到：{number}")
    return True

# 测试断言验证（在生产环境中使用-O标志会被禁用）
print("测试断言验证：")
try:
    validate_positive_number(10)
    print("10的断言验证通过")

    validate_positive_number(-5)
    print("这行不会执行，因为断言失败")
except AssertionError as e:
    print(f"断言失败：{e}")

# 测试基于异常的验证
print("\n测试基于异常的验证：")
try:
    validate_positive_number_exception(10)
    print("10的异常验证通过")

    validate_positive_number_exception(-5)
    print("这行不会执行，因为抛出了异常")
except ValueError as e:
    print(f"异常验证失败：{e}")

"""
断言 vs 异常总结：
- 断言：用于调试，可被禁用，不用于生产代码
- 异常：用于处理运行时错误，总是执行，适合生产代码
- 规则：使用断言检查程序内部错误，使用异常处理外部错误
"""

print("\n=== END OF EXCEPTION HANDLING EXAMPLES ===")