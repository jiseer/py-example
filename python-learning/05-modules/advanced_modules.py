"""
Python 高级模块和包教程
演示了模块导入机制、包管理、动态导入、插件系统等高级特性
"""

import sys
import importlib
import pkgutil
import json
import importlib.util
from pathlib import Path

# 1. 模块导入机制详解
print("=== 模块导入机制详解 ===")

def module_import_mechanism():
    """演示模块导入机制"""
    # Python的模块导入顺序
    print("Python模块导入顺序:")
    print("1. 当前目录")
    print("2. PYTHONPATH环境变量中的目录")
    print("3. Python标准库目录")
    print("4. 第三方包目录（site-packages）")

    # sys.path的查看
    print("\nsys.path包含的目录:")
    for i, path in enumerate(sys.path):
        print(f"{i+1}. {path}")

    # 内置模块列表
    print(f"\nPython内置模块数量: {len(sys.builtin_module_names)}")
    print("部分内置模块:", list(sys.builtin_module_names)[:10])

    # 模块查找过程
    print("\n查找os模块的过程:")
    try:
        os_module = __import__('os')
        print(f"os模块位置: {os_module.__file__}")
        print(f"os模块名称: {os_module.__name__}")
        print(f"os模块加载器: {os_module.__loader__}")
    except ImportError:
        print("无法导入os模块")

module_import_mechanism()

# 2. 动态导入
print("\n=== 动态导入 ===")

def dynamic_import_demo():
    """演示动态导入模块"""
    # 使用importlib动态导入
    print("使用importlib动态导入:")

    try:
        # 动态导入json模块
        json_module = importlib.import_module("json")
        print(f"成功导入json模块: {json_module}")

        # 使用动态导入的模块
        data = {"name": "张三", "age": 25}
        json_str = json_module.dumps(data)
        print(f"JSON字符串: {json_str}")

    except ImportError as e:
        print(f"导入失败: {e}")

    # 基于名称的导入
    module_name = "math"
    if module_name in sys.modules:
        math_module = sys.modules[module_name]
        print(f"从sys.modules获取math模块: {math_module}")
    else:
        print(f"模块 {module_name} 尚未加载")

dynamic_import_demo()

# 3. 插件系统
print("\n=== 插件系统 ===")

def plugin_system_demo():
    """演示简单的插件系统"""
    class PluginManager:
        """插件管理器 - 管理插件的注册、获取和列表展示"""
        def __init__(self):
            """初始化插件管理器，创建空的插件字典"""
            self.plugins = {}

        def register_plugin(self, name, plugin_class):
            """注册插件到管理器
            参数：
                name (str): 插件名称
                plugin_class (class): 插件类
            """
            self.plugins[name] = plugin_class
            print(f"插件 {name} 已注册")

        def get_plugin(self, name):
            """根据名称获取插件实例
            参数：
                name (str): 插件名称
            返回：
                插件实例或None
            """
            if name in self.plugins:
                return self.plugins[name]()
            return None

        def list_plugins(self):
            """列出所有已注册的插件名称
            返回：
                list: 插件名称列表
            """
            return list(self.plugins.keys())

    # 定义插件接口
    class PluginInterface:
        """插件接口 - 定义插件必须实现的方法"""
        def execute(self):
            """执行插件功能（抽象方法，子类必须实现）"""
            raise NotImplementedError

    # 创建插件
    class HelloPlugin(PluginInterface):
        """问候插件 - 实现简单的���候功能"""
        def execute(self):
            """执行问候功能，返回问候语"""
            return "Hello, World!"

    class CalcPlugin(PluginInterface):
        """计算插件 - 实现基本的加减运算功能"""
        def execute(self, a, b, op):
            """执行计算功能
            参数：
                a (int/float): 第一个操作数
                b (int/float): 第二个操作数
                op (str): 运算符（+或-）
            返回：
                计算结果或错误消息
            """
            if op == '+':
                return a + b
            elif op == '-':
                return a - b
            return "Unsupported operation"

    # 使用插件系统
    pm = PluginManager()
    pm.register_plugin("hello", HelloPlugin)
    pm.register_plugin("calc", CalcPlugin)

    print("\n可用插件:")
    for plugin_name in pm.list_plugins():
        print(f"- {plugin_name}")

    # 使用插件
    hello_plugin = pm.get_plugin("hello")
    if hello_plugin:
        print(f"\n问候插件输出: {hello_plugin.execute()}")

    calc_plugin = pm.get_plugin("calc")
    if calc_plugin:
        print(f"计算插件输出: {calc_plugin.execute(10, 5, '+')}")
        print(f"计算插件输出: {calc_plugin.execute(10, 5, '-')}")

plugin_system_demo()

# 4. 模块钩子
print("\n=== 模块钩子 ===")

def module_hooks_demo():
    """演示模块钩子"""
    # 查找可用模块的加载器
    print("可用的模块导入器:")
    for importer, modname, ispkg in pkgutil.iter_modules():
        print(f"- {modname} (包: {ispkg})")

    # 创建自定义导入器
    class CustomImporter:
        """自定义导入器 - 演示模块查找过程"""
        def find_spec(self, name, path, target=None):
            """查找模块规范
            参数：
                name (str): 模块名称
                path: 搜索路径
                target: 目标模块
            返回：
                None（演示用）
            """
            print(f"查找模块: {name}")
            return None

    # 使用钩子（这个演示是概念性的）
    print("\n模块钩子概念:")
    print("- sys.meta_path: 用于查找模块的路径列表")
    print("- sys.path_hooks: 用于导入路径的钩子列表")
    print("- sys.path_importer_cache: 导入器缓存")

module_hooks_demo()

# 5. 模块打包和分发
print("\n=== 模块打包和分发 ===")

def packaging_demo():
    """演示模块打包"""
    # setup.py的基本结构
    setup_example = """
# setup.py示例
from setuptools import setup, find_packages

setup(
    name="my_package",
    version="1.0.0",
    description="我的Python包",
    author="Your Name",
    author_email="your@email.com",
    packages=find_packages(),
    install_requires=[
        "requests",
        "numpy",
    ],
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
    ],
    entry_points={
        'console_scripts': [
            'my-command=my_package.cli:main',
        ],
    },
)
    """
    print("setup.py结构示例:")
    print(setup_example)

    # pyproject.toml现代配置
    pyproject_example = """
# pyproject.toml示例
[build-system]
requires = ["setuptools>=45", "wheel"]
build-backend = "setuptools.build_meta"

[project]
name = "my_package"
version = "1.0.0"
description = "我的Python包"
authors = [
    {name = "Your Name", email = "your@email.com"},
]
dependencies = [
    "requests>=2.25.0",
    "numpy>=1.20.0",
]

[project.scripts]
my-command = "my_package.cli:main"
    """
    print("\npyproject.toml结构示例:")
    print(pyproject_example)

packaging_demo()

# 6. 命名空间包
print("\n=== 命名空间包 ===")

def namespace_package_demo():
    """演示命名空间包"""
    print("命名空间包的特点:")
    print("- 没有__init__.py文件的包")
    print("- 可以分布在多个位置")
    print("- 避免包名冲突")

    # 创建一个命名空间包的示例
    namespace_example = """
# project1/ns_package/module1.py
def hello():
    return "Hello from project1!"

# project2/ns_package/module2.py
def world():
    return "World from project2!"
    """
    print("\n命名空间包示例:")
    print(namespace_example)

namespace_package_demo()

# 7. 模块元数据
print("\n=== 模块元数据 ===")

def metadata_demo():
    """演示模块元数据"""
    import importlib.metadata

    # 获取已安装包的元数据
    try:
        packages = importlib.metadata.distributions()
        print("已安装的包（前5个）:")
        for i, dist in enumerate(packages):
            if i < 5:
                print(f"- {dist.metadata['Name']}: {dist.metadata['Version']}")
    except Exception as e:
        print(f"无法获取包信息: {e}")

    # 模块属性
    print("\nos模块的属性:")
    print(f"- __name__: {os.__name__}")
    print(f"- __file__: {os.__file__}")
    print(f"- __package__: {os.__package__}")
    print(f"- __loader__: {os.__loader__.__class__.__name__}")

metadata_demo()

# 8. 环境和虚拟环境
print("\n=== 环境和虚拟环境 ===")

def environment_demo():
    """演示环境和虚拟环境"""
    # 当前Python信息
    print("Python环境信息:")
    print(f"- 版本: {sys.version}")
    print(f"- 路径: {sys.executable}")
    print(f"- 平台: {sys.platform}")

    # 环境变量
    print("\n环境变量示例:")
    import os
    for key, value in os.environ.items():
        if key.startswith('PYTHON'):
            print(f"{key}: {value}")

    # 创建虚拟环境（概念演示）
    print("\n虚拟环境创建命令:")
    print("# 使用venv创建")
    print("python -m venv myenv")
    print("")
    print("# 使用虚拟环境")
    print("source myenv/bin/activate  # Linux/Mac")
    print("# 或")
    print("myenv\\Scripts\\activate   # Windows")
    print("")
    print("# 安装包")
    print("pip install package_name")

environment_demo()

print("\n=== 高级模块和包教程完成 ===")