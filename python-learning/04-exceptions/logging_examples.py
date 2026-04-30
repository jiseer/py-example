"""
Python 日志记录示例
演示了各种日志记录技术和最佳实践，包括：
- 基本日志设置
- 配置日志级别
- 不同的日志格式
- 上下文日志记录
- 轮转文件处理器
- 定时轮转文件处理器
- 异常日志记录
- 结构化日志记录
- 日志配置文件
- 日志性能考虑
- 日志上下文管理器
- 自定义异常记录器
"""

import logging
import os
from datetime import datetime

# 1. 基本日志设置
print("=== 基本日志设置（BASIC LOGGING SETUP）===")

"""
logging模块的基本用法：
- logging.basicConfig(): 配置基本的日志设置
- logging.getLogger(): 获取或创建logger
- logger.debug(), logger.info(), logger.warning(), logger.error(), logger.critical(): 不同级别的日志

日志级别（从低到高）：
- DEBUG：调试信息，用于诊��问题
- INFO：一般信息，确认程序运行正常
- WARNING：警告信息，表明发生了意外
- ERROR：错误信息，软件无法执行某些功能
- CRITICAL：严重错误，程序可能无法继续运行
"""

# 基本配置
logging.basicConfig(
    level=logging.INFO,  # 只显示INFO及以上级别的日志
    format='%(asctime)s - %(levelname)s - %(message)s'  # 日志格式
)

# 获取当前模块的logger
logger = logging.getLogger(__name__)

# 在不同级别记录日志
logger.debug("这是一个调试消息")  # 不会显示（因为级别是INFO）
logger.info("这是一个信息消息")
logger.warning("这是一个警告消息")
logger.error("这是一个错误消息")
logger.critical("这是一个严重消息")

# 2. 配置日志级别
print("\n=== 配置日志级别（CONFIGURING LOG LEVELS）===")

"""
日志系统的组成部分：
1. Logger（记录器）：记录日志的实体
2. Handler（处理器）：决定日志输出到什么地方（控制台、文件等）
3. Formatter（格式化器）：决定日志的格式
4. Level（级别）：控制日志的详细程度

Handler的类型：
- StreamHandler：输出到控制台
- FileHandler：输出到文件
- RotatingFileHandler：轮转文件（当日志文件达到大小时创建新文件）
- TimedRotatingFileHandler：定时轮转文件
"""

# 创建具有特定级别的logger
app_logger = logging.getLogger("my_app")
app_logger.setLevel(logging.DEBUG)  # 显示所有级别的日志

# 创建控制台处理器
console_handler = logging.StreamHandler()
console_handler.setLevel(logging.INFO)  # 只显示INFO及以上级别的日志

# 创建文件处理器
file_handler = logging.FileHandler('app.log')
file_handler.setLevel(logging.DEBUG)  # 在文件中记录所有级别的日志

# 创建格式化器
formatter = logging.Formatter(
    '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

# 将格式化器添加到处理器
console_handler.setFormatter(formatter)
file_handler.setFormatter(formatter)

# 将处理器添加到logger
app_logger.addHandler(console_handler)
app_logger.addHandler(file_handler)

# 测试不同级别的日志
app_logger.debug("应用程序中的调试消息")
app_logger.info("应用程序中的信息消息")
app_logger.warning("应用程序中的警告消息")

print("查看'app.log'文件以获取详细的日志记录")

# 3. 不同的日志格式
print("\n=== 不同的日志格式（DIFFERENT LOGGING FORMATS）===")

"""
日志格式说明：
- %(asctime)s：日志时间
- %(name)s：logger名称
- %(levelname)s：日志级别
- %(message)s：日志消息
- %(filename)s：文件名
- %(funcName)s：函数名
- %(lineno)d：行号
- %(threadName)s：线程名
- %(process)d：进程ID

不同的日志格式用途：
1. format1：标准格式，包含时间、名称、级别和消息
2. format2：警告优先格式，将级别放在前面
3. format3：简洁格式，只包含名称、级别和消息
"""

# 配置不同的格式
format1 = '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
format2 = '[%(levelname)s] %(asctime)s - %(name)s: %(message)s'
format3 = '%(name)s (%(levelname)s): %(message)s'

# 使用format1的logger
logger1 = logging.getLogger("format1")
logger1.setLevel(logging.DEBUG)
handler1 = logging.StreamHandler()
handler1.setFormatter(logging.Formatter(format1))
logger1.addHandler(handler1)

# 使用format2的logger
logger2 = logging.getLogger("format2")
logger2.setLevel(logging.DEBUG)
handler2 = logging.StreamHandler()
handler2.setFormatter(logging.Formatter(format2))
logger2.addHandler(handler2)

# 使用format3的logger
logger3 = logging.getLogger("format3")
logger3.setLevel(logging.DEBUG)
handler3 = logging.StreamHandler()
handler3.setFormatter(logging.Formatter(format3))
logger3.addHandler(handler3)

# 测试不同的格式
logger1.info("使用format1的测试消息")
logger2.info("使用format2的测试消息")
logger3.info("使用format3的测试消息")

# 4. 带上下文的日志记录
print("\n=== 带上下文的日志记录（LOGGING WITH CONTEXT）===")

"""
上下文日志记录：
- 使用extra参数添加额外的上下文信息
- 所有日志消息都包含相同的上下文数据
- 便于追踪特定操作或用户的日志
- 可以结合结构化日志进行数据分析

extra参数：
- 可以添加任意键值对
- 所有包含extra的日志都会包含这些信息
- 对于追踪特定事件非常有用
"""

# 带上下文的日志记录函数
def process_user(user_id, action):
    """
    处理用户请求，带上下文日志记录
    参数：
        user_id: 用户ID
        action: 操作类型
    返回：
        str: 处理结果，出错返回None
    """
    # 设置额外的上下文信息
    extra = {'user_id': user_id, 'action': action}
    logger = logging.getLogger(__name__)

    # 记录处理请求的日志，包含上下文
    logger.info("正在处理请求", extra=extra)

    # 模拟处理过程
    try:
        result = f"用户 {user_id} {action}"
        # 记录处理成功的日志
        logger.debug(f"处理成功：{result}", extra=extra)
        return result
    except Exception as e:
        # 记录处理失败的日志
        logger.error(f"处理失败：{e}", extra=extra)
        return None

# 测试上下文日志记录
process_user(123, "login")
process_user(456, "delete_post")
process_user(789, "update_profile")

# 5. 轮转文件处理器
print("\n=== 轮转文件处理器（ROTATING FILE HANDLER）===")

"""
RotatingFileHandler（轮转文件处理器）：
- 当日志文件达到指定大小时创建新文件
- 保留指定数量的备份文件
- 防止单个日志文件过大
- 常用于长期运行的程序

参数说明：
- filename：日志文件名
- maxBytes：单个日志文件的最大字节数
- backupCount：保留的备份文件数量
- 当文件达到maxBytes时，重命名为rotating.log.1
- 原文件清空继续写入
- 如果rotating.log.1已存在，则重命名为rotating.log.2，以此类推
"""

from logging.handlers import RotatingFileHandler

# 创建轮转文件处理器
rotating_handler = RotatingFileHandler(
    'rotating.log',
    maxBytes=1024,  # 1KB（为了演示设置得很小）
    backupCount=3    # 保留3个备份文件
)
rotating_handler.setLevel(logging.INFO)

# 创建使用轮转处理器的logger
rotating_logger = logging.getLogger("rotating")
rotating_logger.addHandler(rotating_handler)

# 生成大量日志消息来触发轮转
for i in range(100):
    rotating_logger.info(f"日志消息 {i}")

print("查看'rotating.log'文件以获取轮转后的日志")

# 6. Timed Rotating File Handler
print("\n=== TIMED ROTATING FILE HANDLER ===")

from logging.handlers import TimedRotatingFileHandler

# Create timed rotating file handler (backup every minute)
timed_handler = TimedRotatingFileHandler(
    'timed.log',
    when='M',  # Minutes
    interval=1,
    backupCount=5
)
timed_handler.setLevel(logging.INFO)

# Create logger with timed handler
timed_logger = logging.getLogger("timed")
timed_logger.addHandler(timed_handler)

# Log current time
timed_logger.info(f"Current time: {datetime.now()}")

print("Check 'timed.log' file for timed rotated logs")

# 7. Logging Exceptions
print("\n=== LOGGING EXCEPTIONS ===")

def risky_operation(x):
    """Function that might raise exceptions"""
    try:
        if x == 0:
            raise ZeroDivisionError("Cannot divide by zero")
        if x < 0:
            raise ValueError("Negative value not allowed")
        result = 100 / x
        logger.info(f"Operation successful: {result}")
        return result
    except Exception as e:
        logger.error(f"Operation failed with {x}", exc_info=True)
        logger.exception(f"Operation failed with {x}")  # Includes traceback
        return None

# Test exception logging
risky_operation(10)
risky_operation(0)
risky_operation(-5)

# 8. Structured Logging
print("\n=== STRUCTURED LOGGING ===")

import json

# Custom formatter for structured logging
class JSONFormatter(logging.Formatter):
    def format(self, record):
        log_entry = {
            'timestamp': datetime.fromtimestamp(record.created).isoformat(),
            'level': record.levelname,
            'logger': record.name,
            'message': record.getMessage(),
            'line': record.lineno
        }
        if hasattr(record, 'user_id'):
            log_entry['user_id'] = record.user_id
        return json.dumps(log_entry)

# Create structured logger
structured_logger = logging.getLogger("structured")
structured_handler = logging.StreamHandler()
structured_handler.setFormatter(JSONFormatter())
structured_logger.addHandler(structured_handler)

# Log with structured data
structured_logger.info("User login", extra={'user_id': 123})
structured_logger.warning("Rate limit exceeded", extra={'user_id': 456, 'requests': 1001})

# 9. Logging Configuration File
print("\n=== LOGGING CONFIGURATION FILE ===")

# Create logging configuration
logging_config = {
    'version': 1,
    'disable_existing_loggers': False,
    'formatters': {
        'standard': {
            'format': '%(asctime)s [%(levelname)s] %(name)s: %(message)s'
        },
        'detailed': {
            'format': '%(asctime)s [%(levelname)s] %(name)s (%(filename)s:%(lineno)d): %(message)s'
        }
    },
    'handlers': {
        'console': {
            'class': 'logging.StreamHandler',
            'level': 'INFO',
            'formatter': 'standard',
            'stream': 'ext://sys.stdout'
        },
        'file': {
            'class': 'logging.FileHandler',
            'level': 'DEBUG',
            'formatter': 'detailed',
            'filename': 'config_app.log',
            'mode': 'a'
        }
    },
    'loggers': {
        '': {
            'handlers': ['console', 'file'],
            'level': 'DEBUG',
            'propagate': False
        }
    }
}

# Write config to file
import yaml
with open('logging_config.yaml', 'w') as f:
    yaml.dump(logging_config, f)

print("Logging configuration saved to 'logging_config.yaml'")

# 10. Logging Performance Considerations
print("\n=== LOGGING PERFORMANCE ===")

import time

# Logger with no handler (fastest)
fast_logger = logging.getLogger("fast")

# Logger with handler (slower)
slow_logger = logging.getLogger("slow")
slow_handler = logging.StreamHandler()
slow_logger.addHandler(slow_handler)

# Test performance
def benchmark(logger, iterations=10000):
    start_time = time.time()
    for _ in range(iterations):
        logger.debug("Debug message")
    end_time = time.time()
    return end_time - start_time

# Benchmark fast logger (should be fast due to disabled handlers)
fast_logger.disabled = True  # Disable handlers for benchmark
fast_time = benchmark(fast_logger)
print(f"Fast logger time: {fast_time:.4f} seconds")

# Benchmark slow logger (will be slower)
slow_time = benchmark(slow_logger)
print(f"Slow logger time: {slow_time:.4f} seconds")

# Enable proper logging for future use
fast_logger.disabled = False

# 11. Context Manager for Logging
print("\n=== CONTEXT MANAGER FOR LOGGING ===")

class LoggingContext:
    """Context manager for temporary log level changes"""

    def __init__(self, logger, level):
        self.logger = logger
        self.level = level
        self.original_level = logger.level

    def __enter__(self):
        self.logger.setLevel(self.level)
        return self.logger

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.logger.setLevel(self.original_level)

# Use context manager
logger = logging.getLogger("context")

# Set level to DEBUG temporarily
with LoggingContext(logger, logging.DEBUG):
    logger.debug("This debug message will show")
    logger.info("This info message will show")

logger.debug("This debug message won't show (level back to INFO)")

# 12. Custom Exception Logger
print("\n=== CUSTOM EXCEPTION LOGGER ===")

class ExceptionLogger:
    """Custom exception logger"""

    def __init__(self, logger_name):
        self.logger = logging.getLogger(logger_name)
        self.logger.setLevel(logging.DEBUG)

        # Create file handler
        handler = logging.FileHandler('exceptions.log')
        handler.setLevel(logging.ERROR)

        # Create formatter
        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        )
        handler.setFormatter(formatter)

        self.logger.addHandler(handler)

    def log_exception(self, exception, context=None):
        """Log exception with context"""
        message = f"Exception: {str(exception)}"
        if context:
            message += f" | Context: {context}"
        self.logger.error(message, exc_info=True)

    def log_error(self, message, context=None):
        """Log error message with context"""
        if context:
            message += f" | Context: {context}"
        self.logger.error(message)

# Use custom exception logger
ex_logger = ExceptionLogger("custom")

try:
    result = 1 / 0
except Exception as e:
    ex_logger.log_exception(e, "Division operation")

ex_logger.log_error("Failed to process request", {"user_id": 123, "action": "update"})

print("\nCheck 'exceptions.log' for custom exception logs")
print("\n=== END OF LOGGING EXAMPLES ===")