"""
高级Python面向对象编程概念
演示了更高级的OOP特性：
- 抽象类（Abstract classes）
- 多重继承（Multiple inheritance）
- Mixins（混入类）
- 装饰器（Decorators）
- 元类（Metaclasses）
- 抽象基类（ABC）
- 数据类（Dataclasses）
- 属性验证（Property validation）
"""

from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import List, Optional

# 1. 抽象类（Abstract Classes）
print("=== 抽象类（ABSTRACT CLASSES）===")

"""
抽象类：
- 使用ABC（Abstract Base Class）作为基类
- 使用@abstractmethod装饰器定义抽象方法
- 抽象类不能被实例化，只能被继承
- 子类必须实现所有抽象方法
- 用于定义接口和规范
"""

class Shape(ABC):
    """
    形状的抽象基类
    定义了所有形状必须实现的方法
    """

    @abstractmethod
    def area(self) -> float:
        """
        计算形状的面积
        这是一个抽象方法，子类必须实现
        返回：
            float: 面积值
        """
        pass

    @abstractmethod
    def perimeter(self) -> float:
        """
        计算形状的周长
        这是一个抽象方法，子类必须实现
        返回：
            float: 周长值
        """
        pass

    @abstractmethod
    def __str__(self) -> str:
        """
        形状的字符串表示
        这是一个抽象方法，子类必须实现
        返回：
            str: 形状的描述字符串
        """
        pass

class Rectangle(Shape):
    """
    矩形类
    继承自Shape抽象基类，实现了所有抽象方法
    """

    def __init__(self, width: float, height: float):
        """
        矩形构造方法
        参数：
            width (float): 矩形的宽度
            height (float): 矩形的高度
        """
        self.width = width
        self.height = height

    def area(self) -> float:
        """
        实现抽象方法：计算矩形面积
        返回：
            float: 面积 = 宽度 × 高度
        """
        return self.width * self.height

    def perimeter(self) -> float:
        """
        实现抽象方法：计算矩形周长
        返回：
            float: 周长 = 2 × (宽度 + 高度)
        """
        return 2 * (self.width + self.height)

    def __str__(self) -> str:
        """
        实现抽象方法：矩形字符串表示
        返回：
            str: 矩形的描述字符串
        """
        return f"Rectangle({self.width}x{self.height})"

class Circle(Shape):
    """
    圆形类
    继承自Shape抽象基类，实现了所有抽象方法
    """

    def __init__(self, radius: float):
        """
        圆形构造方法
        参数：
            radius (float): 圆的半径
        """
        self.radius = radius

    def area(self) -> float:
        """
        实现抽象方法：计算圆形面积
        返回：
            float: 面积 = π × 半径²
        """
        return 3.14159 * self.radius ** 2

    def perimeter(self) -> float:
        """
        实现抽象方法：计算圆形周长（ circumference）
        返回：
            float: 周长 = 2 × π × 半径
        """
        return 2 * 3.14159 * self.radius

    def __str__(self) -> str:
        """
        实现抽象方法：圆形字符串表示
        返回：
            str: 圆形的描述字符串
        """
        return f"Circle(r={self.radius})"

# Using abstract classes
shapes = [
    Rectangle(5, 3),
    Circle(2.5)
]

for shape in shapes:
    print(f"{shape}")
    print(f"Area: {shape.area():.2f}")
    print(f"Perimeter: {shape.perimeter():.2f}")
    print()

# 2. 多重继承（Multiple Inheritance）
print("=== 多重继承（MULTIPLE INHERITANCE）===")

"""
多重继承：
- 一个类可以继承多个父类
- 子类获得所有父类的属性和方法
- 注意方法解析顺序（MRO - Method Resolution Order）
- 使用super()调用父类方法时要小心

Mixin（混入类）：
- 为类添加特定功能的类
- 通常不单独使用，而是被继承
- 提供可重用的功能组件
"""

class Flyable:
    """
    飞行能力的混入类（Mixin）
    为对象添加飞行相关的功能
    """

    def fly(self) -> str:
        """
        飞行行为
        返回：
            str: 飞行的描述
        """
        return "Flying high!"

    def land(self) -> str:
        """
        降落行为
        返回：
            str: 降落的描述
        """
        return "Landing safely"

class Swimmable:
    """
    游泳能力的混入类（Mixin）
    为对象添加游泳相关的功能
    """

    def swim(self) -> str:
        """
        游泳行为
        返回：
            str: 游泳的描述
        """
        return "Swimming gracefully"

    def dive(self) -> str:
        """
            潜水行为
        返回：
            str: 潜水的描述
        """
        return "Diving deep"

class Bird(Flyable, Swimmable):
    """
    鸟类
    同时继承了飞行能力和游泳能力
    """

    def __init__(self, name: str):
        """
        鸟的构造方法
        参数：
            name (str): 鸟的名字
        """
        self.name = name

    def __str__(self) -> str:
        """
        鸟的字符串表示
        返回：
            str: 鸟的描述
        """
        return f"Bird: {self.name}"

class Duck(Bird):
    """
    鸭子类
    继承自Bird，添加了鸭子特有的行为
    """

    def __init__(self, name: str):
        """
        鸭子构造方法
        使用super()调用父类的构造方法
        参数：
            name (str): 鸭子的名字
        """
        super().__init__(name)

    def quack(self) -> str:
        """
        鸭子特有的行为：叫
        返回：
            str: 鸭子叫的声音
        """
        return f"{self.name} says Quack!"

# Using multiple inheritance
duck = Duck("Donald")
print(duck)
print(duck.fly())
print(duck.swim())
print(duck.quack())
print(duck.dive())

# 3. Mixins（混入类）
print("\n=== Mixins（混入类）===")

"""
Mixins的使用场景：
1. 为类添加序列化功能（JSON、XML、CSV等）
2. 添加日志记录功能
3. 添加权限检查功能
4. 添加缓存功能
5. 任何可重用的功能组件

Mixins的优势：
- 功能复用：多个类可以混入相同的功能
- 解耦：将功能从主业务逻辑中分离
- 组合：通过组合多个混入类获得丰富功能
"""

class JSONSerializable:
    """
    JSON序列化混入类
    为对象添加转换为JSON格式的能力
    """

    def to_dict(self) -> dict:
        """
        将对象转换为字典
        返回：
            dict: 对象的属性字典
        """
        return self.__dict__

class CSVSerializable:
    """
    CSV序列化混入类
    为对象添加转换为CSV格式的能力
    """

    def to_csv_row(self) -> str:
        """
        将对象转换为CSV行
        返回：
            str: CSV格式的字符串
        """
        return ",".join(str(value) for value in self.__dict__.values())

class Product(JSONSerializable, CSVSerializable):
    """
    产品类
    同时具有JSON和CSV序列化功能
    通过多重继承混入两个混入类
    """

    def __init__(self, name: str, price: float, category: str):
        """
        产品构造方法
        参数：
            name (str): 产品名称
            price (float): 产品价格
            category (str): 产品类别
        """
        self.name = name
        self.price = price
        self.category = category

# Using mixins
product = Product("Laptop", 999.99, "Electronics")
print(f"Product: {product}")
print(f"Dict: {product.to_dict()}")
print(f"CSV: {product.to_csv_row()}")

# 4. 类装饰器（Decorators with Classes）
print("\n=== 类装饰器（DECORATORS WITH CLASSES）===")

"""
装饰器（Decorators）：
- 函数或类，接受另一个函数或类作为输入
- 返回一个新的函数或类
- 用于在不修改源代码的情况下扩展功能
- 可以用于函数、方法和类

单例模式（Singleton）：
- 确保一个类只有一个实例
- 提供全局访问点
- 常用于配置管理、数据库连接等场景
"""

def singleton(cls):
    """
    单例装饰器
    确保被装饰的类只有一个实例
    参数：
        cls: 要装饰的类
    返回：
        装饰后的类
    """
    instances = {}  # 存储已创建的实例

    def get_instance(*args, **kwargs):
        """
        获取单例实例的内部函数
        如果实例不存在则创建，否则返回已存在的实例
        """
        if cls not in instances:
            instances[cls] = cls(*args, **kwargs)
        return instances[cls]

    return get_instance

@singleton
class DatabaseConnection:
    """
    数据库连接类（使用单例装饰器）
    确保整个应用程序只有一个数据库连接实例
    """

    def __init__(self):
        """
        数据库连接构造方法
        只会被调用一次（因为使用了单例装饰器）
        """
        print("Database connection created")

    def query(self, sql: str) -> str:
        """
        执行SQL查询
        参数：
            sql (str): 要执行的SQL语句
        返回：
            str: 查询结果描述
        """
        return f"Executing: {sql}"

@singleton
class ConfigManager:
    """
    配置管理类（使用单例装饰器）
    确保全局只有一个配置管理器实例
    """

    def __init__(self):
        """
        配置管理器构造方法
        初始化设置字典
        """
        self.settings = {}
        print("Config manager initialized")

# Using singleton decorator
db1 = DatabaseConnection()
db2 = DatabaseConnection()
print(f"Same instance? {db1 is db2}")

config1 = ConfigManager()
config2 = ConfigManager()
print(f"Same config? {config1 is config2}")

# 5. 属性验证（Properties and Property Validation）
print("\n=== 属性验证（PROPERTY VALIDATION）===")

"""
属性验证的意义：
- 确保数据的有效性和一致性
- 隐藏实现细节，提供清晰的API
- 在设置值时执行业务逻辑
- 防止无效数据被设置

@property装饰器的好处：
1. 语法简洁：student.name 而不是 student.get_name()
2. 验证逻辑：可以在setter中添加验证
3. 计算属性：可以动态计算属性值
4. 保持向后兼容
"""

class Student:
    """
    学生类
    展示了属性验证的使用
    """

    def __init__(self, name: str, age: int):
        """
        学生构造方法
        使用属性的setter进行验证
        参数：
            name (str): 学生姓名
            age (int): 学生年龄
        """
        self.name = name  # 调用name的setter
        self.age = age    # 调用age的setter
        self._grades = []  # 私有属性：成绩列表

    @property
    def name(self) -> str:
        """
        姓名的getter方法
        返回：
            str: 学生姓名
        """
        return self._name

    @name.setter
    def name(self, value: str):
        """
        姓名的setter方法
        验证姓名不能为空
        参数：
            value (str): 要设置的姓名
        """
        if not value.strip():
            raise ValueError("姓名不能为空")
        self._name = value.strip()  # 去除首尾空格

    @property
    def age(self) -> int:
        """
        年龄的getter方法
        返回：
            int: 学生年龄
        """
        return self._age

    @age.setter
    def age(self, value: int):
        """
        年龄的setter方法
        验证年龄必须在合理范围内
        参数：
            value (int): 要设置的年龄
        """
        if value < 0 or value > 120:
            raise ValueError("年龄必须在0到120之间")
        self._age = value

    @property
    def average_grade(self) -> float:
        """
        平均成绩的计算属性
        只读属性，没有setter
        返回：
            float: 平均成绩，如果没有成绩返回0.0
        """
        if not self._grades:
            return 0.0
        return sum(self._grades) / len(self._grades)

    def add_grade(self, grade: float):
        """
        添加成绩方法
        验证成绩必须在0到100之间
        参数：
            grade (float): 要添加的成绩
        """
        if 0 <= grade <= 100:
            self._grades.append(grade)
        else:
            raise ValueError("成绩必须在0到100之间")

    def __str__(self) -> str:
        """
        学生字符串表示
        返回：
            str: 学生信息字符串
        """
        return f"学生: {self.name}, 年龄: {self.age}, 平均成绩: {self.average_grade:.2f}"

# Using property validation
try:
    student = Student("Alice", 20)
    student.add_grade(85)
    student.add_grade(92)
    student.add_grade(78)
    print(student)

    # This will raise an error
    student.age = 150
except ValueError as e:
    print(f"Error: {e}")

# 6. 数据类（Dataclasses - Python 3.7+）
print("\n=== 数据类（DATACLASSES）===")

"""
数据类（Dataclasses）：
- Python 3.7+引入的特性
- 使用@dataclass装饰器
- 自动生成特殊方法（__init__, __repr__, __eq__等）
- 简化类的定义，减少样板代码
- 支持类型注解和默认值

数据类的优势：
1. 减少样板代码
2. 自动生成常用方法
3. 支持类型提示
4. 可定制生成的行为
5. 更清晰的代码结构
"""

@dataclass
class Person:
    """
    数据类示例：人员信息
    自动生成__init__, __repr__, __eq__等方法
    """
    name: str              # 必需字段：姓名
    age: int               # 必需字段：年龄
    email: str             # 必需字段：邮箱
    is_active: bool = True # 可选字段：是否激活，默认为True

    def is_adult(self) -> bool:
        """
        自定义方法：判断是否成年
        返回：
            bool: 如果年龄大于等于18返回True
        """
        return self.age >= 18

# 使用数据类
person1 = Person("Bob", 25, "bob@example.com")
person2 = Person("Charlie", 17, "charlie@example.com", False)

print(f"自动生成的__repr__: {person1}")
print(f"是否成年: {person1.name} {person1.is_adult()}")
print(f"自动生成的__repr__: {person2}")
print(f"是否成年: {person2.name} {person2.is_adult()}")

"""
数据类的常用特性：
- 自动生成__init__方法
- 自动生成__repr__方法（用于调试）
- 自动生成__eq__方法（用于比较）
- 支持字段默认值
- 支持字段类型注解
- 可以使用field()定制字段行为
"""

# 7. 元类（Metaclasses）
print("\n=== 元类（METACLASSES）===")

"""
元类（Metaclasses）：
- 类的类（class of classes）
- 控制类的创建行为
- 当定义类时自动调用
- 用于实现单例模式、注册模式等高级模式

元类的工作原理：
1. 类定义时，元类被调用
2. 元类可以修改类的行为
3. 元类返回最终的类对象
4. 元类用于创建类的工厂

元类的使用场景：
- 单例模式
- 注册模式
- ORM框架
- 动态类创建
- AOP（面向切面编程）
"""

class SingletonMeta(type):
    """
    单例元类（Metaclass for singleton pattern）
    使用元类实现单例模式
    """

    def __init__(cls, name, bases, dct):
        """
        元类的__init__方法
        在类创建时被调用
        参数：
            cls: 正在创建的类
            name: 类名
            bases: 父类元组
            dct: 类的字典（包含属性和方法）
        """
        super().__init__(name, bases, dct)
        cls._instance = None  # 初始化实例变量

    def __call__(cls, *args, **kwargs):
        """
        元类的__call__方法
        当创建类的实例时被调用
        参数：
            *args, **kwargs: 传递给类构造方法的参数
        返回：
            类的实例
        """
        if cls._instance is None:
            # 如果实例不存在，创建新实例
            cls._instance = super().__call__(*args, **kwargs)
        # 返回已存在的实例
        return cls._instance

class SingletonClass(metaclass=SingletonMeta):
    """
    使用元类实现的单例类
    整个应用程序只有一个实例
    """

    def __init__(self, value):
        """
        单例类的构造方法
        只会被调用一次
        参数：
            value: 单例值
        """
        self.value = value

# 使用元类创建单例
singleton1 = SingletonClass("first")
singleton2 = SingletonClass("second")
print(f"是否是同一个实例? {singleton1 is singleton2}")
print(f"值: {singleton1.value}")

"""
元类 vs 装饰器：
- 装饰器修改类的方法，元类修改类的创建过程
- 装饰器用于运行时修改，元类用于类定义时修改
- 元类更强大，但也更复杂
"""

# 8. 使用ABC的抽象基类
print("\n=== 使用ABC的抽象基类（ABC WITH SPECIFICATIONS）===")

"""
ABC（Abstract Base Classes）：
- Python内置的抽象基类模块
- 提供更强大的抽象类功能
- 支持isinstance()和issubclass()检查
- 可以定义抽象方法和抽象属性
- 与abc模块结合使用

ABC的优势：
1. 更好的类型检查
2. 更清晰的接口定义
3. 支持运行时类型检查
4. 可以定义抽象属性
5. 与鸭子类型形成对比
"""

class Transport(ABC):
    """
    交通工具抽象基类
    定义了所有交通工具必须实现的方法
    """

    @abstractmethod
    def get_max_speed(self) -> float:
        """
        获取最大速度
        抽象方法，子类必须实现
        返回：
            float: 最大速度（单位：km/h）
        """
        pass

    @abstractmethod
    def get_capacity(self) -> int:
        """
        获取载客量
        抽象方法，子类必须实现
        返回：
            int: 载客人数
        """
        pass

class Car(Transport):
    """
    汽车类
    实现Transport抽象基类
    """

    def __init__(self, max_speed: float, capacity: int):
        """
        汽车构造方法
        参数：
            max_speed (float): 最大速度
            capacity (int): 载客量
        """
        self.max_speed = max_speed
        self.capacity = capacity

    def get_max_speed(self) -> float:
        """实现抽象方法：获取最大速度"""
        return self.max_speed

    def get_capacity(self) -> int:
        """实现抽象方法：获取载客量"""
        return self.capacity

class Boat(Transport):
    """
    船类
    实现Transport抽象基类
    """

    def __init__(self, max_speed: float, capacity: int):
        """
        船构造方法
        参数：
            max_speed (float): 最大速度
            capacity (int): 载客量
        """
        self.max_speed = max_speed
        self.capacity = capacity

    def get_max_speed(self) -> float:
        """实现抽象方法：获取最大速度"""
        return self.max_speed

    def get_capacity(self) -> int:
        """实现抽象方法：获取载客量"""
        return self.capacity

# 使用ABC
transports = [Car(120, 5), Boat(40, 8)]
for transport in transports:
    print(f"交通工具最大速度: {transport.get_max_speed()} km/h, 载客量: {transport.get_capacity()}人")

"""
ABC的使用建议：
1. 当需要严格的接口定义时使用
2. 当需要运行时类型检查时使用
3. 当需要强制实现某些方法时使用
4. 与鸭子类型（Duck Typing）形成对比
"""

print("\n=== 高级OOP示例结束 ===")

print("\n=== END OF ADVANCED OOP EXAMPLES ===")