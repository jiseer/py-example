"""
Python 面向对象编程（OOP）基础
演示基本的OOP概念，包括类、对象、继承、多态等

主要内容：
1. 类的定义和对象创建
2. 继承（Inheritance）
3. 多态（Polymorphism）
4. 方法重写（Method Overriding）
5. 类方法和静态方法
6. 属性（Properties）
7. 魔术方法（Dunder Methods）
"""

# 1. 基本类定义
print("=== 基本类定义 ===")

class Dog:
    """
    狗类示例
    演示了类的定义、属性和方法的基本概念
    """

    # 类属性（Class attribute） - 所有实例共享的属性
    species = "Canis familiaris"  # 物种：所有狗都是这个物种

    def __init__(self, name, age, breed):
        """
        构造方法（Constructor method）
        创建新狗对象时自动调用
        参数：
            name (str): 狗的名字
            age (int): 狗的年龄
            breed (str): 狗的品种
        """
        # 实例属性（Instance attribute） - 每个实例特有的属性
        self.name = name  # 名字
        self.age = age    # 年龄
        self.breed = breed  # 品种
        self.is_awake = True  # 是否醒着，初始为True

    def bark(self):
        """
        实例方法（Instance method）
        狗叫的行为
        返回：
            str: 狗叫的声音
        """
        return f"{self.name} says Woof!"

    def sleep(self):
        """
        实例方法
        狗睡觉的行为
        返回：
            str: 狗睡觉的消息
        """
        self.is_awake = False  # 修改实例属性：狗睡着了
        return f"{self.name} is now sleeping."

    def wake_up(self):
        """
        实例方法
        狗醒来的行为
        返回：
            str: 狗醒来的消息
        """
        self.is_awake = True  # 修改实例属性：狗醒了
        return f"{self.name} woke up."

    def __str__(self):
        """
        字符串表示方法
        当使用print()或str()时自动调用
        返回：
            str: 狗的字符串描述
        """
        return f"{self.name} is a {self.age}-year-old {self.breed}"

# 创建对象（Creating objects）
dog1 = Dog("Rex", 5, "German Shepherd")  # 创建第一个狗对象
dog2 = Dog("Bella", 3, "Golden Retriever")  # 创建第二个狗对象

# 使用对象
print(dog1)  # 自动调用__str__方法
print(dog2)  # 自动调用__str__方法
print(f"{dog1.name}的物种: {Dog.species}")  # 访问类属性
print(dog1.bark())  # 调用实例方法
print(dog2.sleep())  # 调用实例方法
print(f"{dog1.name}醒着吗? {dog1.is_awake}")  # 访问实例属性
print(f"{dog2.name}醒着吗? {dog2.is_awake}")  # 访问实例属性

# 2. Inheritance
print("\n=== INHERITANCE ===")

class Animal:
    """
    动物基类（Base Animal class）
    这是一个抽象基类，定义了动物的基本属性和行为
    """

    def __init__(self, name, age):
        """
        动物构造方法
        参数：
            name (str): 动物的名字
            age (int): 动物的年龄
        """
        self.name = name
        self.age = age

    def speak(self):
        """
        speak()方法 - 抽象方法
        这个方法必须在子类中实现，否则会抛出NotImplementedError
        这是多态的基础
        """
        raise NotImplementedError("Subclass must implement abstract method")

    def __str__(self):
        """
        字符串表示方法
        返回动物的描述信息
        """
        return f"{self.name} is {self.age} years old"

class Cat(Animal):
    """
    猫类（Cat class）
    继承自Animal类，实现了speak()方法并添加了猫特有的行为
    """

    def __init__(self, name, age, color):
        """
        猫构造方法
        使用super()调用父类的构造方法
        参数：
            name (str): 猫的名字
            age (int): 猫的年龄
            color (str): 猫的颜色
        """
        super().__init__(name, age)  # 调用父类的__init__方法
        self.color = color  # 猫特有的属性：颜色

    def speak(self):
        """
        重写父类的speak()方法
        猫的叫声
        返回：
            str: 猫叫的声音
        """
        return f"{self.name} says Meow!"

    def purr(self):
        """
        猫特有的行为：呼噜声
        返回：
            str: 猫呼噜的声音
        """
        return f"{self.name} is purring..."

class Parrot(Animal):
    """
    鹦鹉类（Parrot class）
    继承自Animal类，展示了条件逻辑和多态
    """

    def __init__(self, name, age, can_talk):
        """
        鹦鹉构造方法
        参数：
            name (str): 鹦鹉的名字
            age (int): 鹦鹉的年龄
            can_talk (bool): 是否会说话
        """
        super().__init__(name, age)  # 调用父类的构造方法
        self.can_talk = can_talk  # 鹦鹉特有的属性：是否会说人话

    def speak(self):
        """
        重写父类的speak()方法
        根据鹦鹉是否会说话返回不同的叫声
        返回：
            str: 鹦鹉的说话声或叫声
        """
        if self.can_talk:
            return f"{self.name} says Hello!"
        else:
            return f"{self.name} squawks!"

# Creating instances of derived classes
cat = Cat("Whiskers", 2, "gray")
parrot = Parrot("Polly", 5, True)

print(cat)
print(cat.speak())
print(cat.purr())

print(parrot)
print(parrot.speak())

# 3. 多态（Polymorphism）
print("\n=== 多态（PolYMMORPHISM）===")

def animal_sound(animal):
    """
    演示多态的函数
    这个函数接受任何Animal或其子类的对象
    由于多态，它会调用每个对象自己的speak()方法
    参数：
        animal: Animal或其子类的对象
    """
    print(f"{animal.name} says: {animal.speak()}")

"""
多态的意义：
1. dog1、cat、parrot虽然类型不同，但都是Animal的子类
2. 它们都可以调用speak()方法，但实现方式不同
3. animal_sound函数不需要知道具体的动物类型，只需要知道它有speak()方法
4. 这提高了代码的灵活性和可扩展性
"""

animals = [dog1, cat, parrot]
for animal in animals:
    animal_sound(animal)

# 4. 方法重写（Method Overriding）
print("\n=== 方法重写（METHOD OVERRIDING）===")

class Vehicle:
    """
    车辆基类
    定义了基本的启动和停止引擎的方法
    """
    def start_engine(self):
        """启动引擎的基本实现"""
        return "Engine started"

    def stop_engine(self):
        """停止引擎的基本实现"""
        return "Engine stopped"

class Car(Vehicle):
    """
    汽车类
    继承自Vehicle，重写了start_engine方法
    """
    def start_engine(self):
        """
        重写父类的start_engine方法
        汽车用钥匙启动引擎
        返回：
            str: 汽车启动的消息
        """
        return "Car engine started with key"

    def honk(self):
        """汽车特有的行为：鸣笛"""
        return "Beep beep!"

class ElectricCar(Car):
    """
    电动汽车类
    继承自Car，进一步重写了start_engine方法
    展示了多层继承和方法重写
    """
    def start_engine(self):
        """
        再次重写start_engine方法
        电动汽车启动没有声音
        返回：
            str: 电动汽车启动的消息
        """
        return "Electric car engine started silently"

    def charge(self):
        """电动汽车特有的行为：充电"""
        return "Charging battery..."

"""
方法重写的意义：
1. 子类可以根据需要修改父类的方法实现
2. 保持了继承的优点（代码复用）
3. 同时能够定制特定的行为
4. ElectricCar -> Car -> Vehicle 形成了继承层次
"""

# 测试重写的方法
vehicle = Vehicle()
car = Car()
electric_car = ElectricCar()

print("车辆类:", vehicle.start_engine())
print("汽车类（重写后）:", car.start_engine())
print("电动汽车类（二次重写后）:", electric_car.start_engine())
print("汽车特有方法:", car.honk())
print("电动汽车特有方法:", electric_car.charge())

# 5. 类方法和静态方法
print("\n=== 类方法和静态方法（CLASS METHODS AND STATIC METHODS）===")

class MathOperations:
    """
    数学运算类
    演示了类方法和静态方法的用法
    """

    # 类方法（@classmethod）
    """
    类方法特点：
    1. 使用@classmethod装饰器
    2. 第一个参数是cls（类本身）
    3. 可以访问类属性和类方法
    4. 可以通过类名或实例调用
    5. 通常用于创建工厂方法或操作类级别的方法
    """
    @classmethod
    def circle_area(cls, radius):
        """
        计算圆面积的类方法
        cls参数代表类本身（MathOperations）
        参数：
            radius (float): 圆的半径
        返回：
            float: 圆的面积
        """
        pi = 3.14159  # 圆周率
        return pi * radius ** 2

    # 静态方法（@staticmethod）
    """
    静态方法特点：
    1. 使用@staticmethod装饰器
    2. 不需要self或cls参数
    3. 不能访问实例属性或类属性
    4. 纯粹的工具函数，与类相关但不依赖类或实例
    5. 可以通过类名或实例调用
    """
    @staticmethod
    def factorial(n):
        """
        计算阶乘的静态方法
        参数：
            n (int): 要计算阶乘的数字
        返回：
            int: n的阶乘
        """
        if n == 0 or n == 1:
            return 1
        return n * MathOperations.factorial(n - 1)

    @staticmethod
    def is_prime(n):
        """
        判断一个数是否为素数的静态方法
        参数：
            n (int): 要判断的数字
        返回：
            bool: 如果是素数返回True，否则返回False
        """
        if n < 2:
            return False
        # 检查从2到sqrt(n)的所有数
        for i in range(2, int(n**0.5) + 1):
            if n % i == 0:
                return False
        return True

"""
类方法 vs 实例方法 vs 静态方法：
1. 实例方法：self参数，可以访问实例属性
2. 类方法：cls参数，可以访问类属性
3. 静态方法：无特殊参数，纯粹的函数
"""

# 测试类方法和静态方法
print(f"半径为5的圆面积: {MathOperations.circle_area(5)}")
print(f"5的阶乘: {MathOperations.factorial(5)}")
print(f"17是素数吗？ {MathOperations.is_prime(17)}")

# 6. 属性（Properties - Getters, Setters, Deleters）
print("\n=== 属性（PROPERTIES）===")

class BankAccount:
    """
    银行账户类
    演示了@property装饰器的使用，实现getter、setter和deleter
    """

    def __init__(self, balance=0):
        """
        银行账户构造方法
        参数：
            balance (float): 初始余额，默认为0
        """
        self._balance = balance  # Protected属性（使用下划线前缀）

    """
    属性装饰器（@property）：
    - 将方法转换为属性的访问方式
    - 提供更优雅的语法（account.balance而不是account.get_balance()）
    - 可以隐藏实现细节，提供数据验证
    - 支持getter、setter和deleter
    """

    @property
    def balance(self):
        """
        余额的getter方法
        返回：
            float: 账户余额
        """
        return self._balance

    @balance.setter
    def balance(self, value):
        """
        余额的setter方法
        提供数据验证逻辑
        参数：
            value (float): 要设置的余额值
        """
        if value < 0:
            print("余额不能为负数！")
            return
        self._balance = value
        print(f"余额已更新为: {self._balance}")

    @balance.deleter
    def balance(self):
        """
        余额的deleter方法
        删除余额时调用
        """
        print("余额已删除！")
        self._balance = 0

    def deposit(self, amount):
        """
        存款方法
        使用property的setter进行验证
        参数：
            amount (float): 存款金额
        """
        self.balance += amount  # 调用setter，会进行验证

    def withdraw(self, amount):
        """
        取款方法
        检查余额是否足够
        参数：
            amount (float): 取款金额
        """
        if amount <= self.balance:
            self.balance -= amount  # 调用setter，会进行验证
            print(f"取款: {amount}")
        else:
            print("余额不足！")

# 使用属性演示
account = BankAccount(1000)
print(f"初始余额: {account.balance}")

account.deposit(500)
print(f"存款后余额: {account.balance}")

account.withdraw(200)
print(f"取款后余额: {account.balance}")

# 测试setter验证
try:
    account.balance = -100  # 这会触发setter验证
    print("这行不会执行，因为负数余额被拒绝")
except Exception as e:
    print(f"错误处理: {e}")

"""
属性的优势：
1. 语法简洁：account.balance 而不是 account.get_balance()
2. 隐藏实现：用户不知道有getter/setter
3. 数据验证：可以在setter中添加验证逻辑
4. 计算属性：可以动态计算属性值
5. 保持向后兼容：可以轻松添加getter/setter而不改变调用代码
"""

# 7. Dunder方法（魔术方法）
print("\n=== Dunder/魔术方法（DUnder/MAGIC METHODS）===")

class Point:
    """
    点类
    演示了各种dunder（double underscore）方法的使用
    """

    def __init__(self, x, y):
        """
        点的构��方法
        参数：
            x (int): x坐标
            y (int): y坐标
        """
        self.x = x
        self.y = y

    """
    Dunder方法（魔术方法）：
    - 以双下划线开头和结尾的方法（如__add__）
    - 为Python内置操作提供自定义行为
    - 使对象可以像内置类型一样工作
    - 也称为特殊方法或魔术方法
    """

    def __add__(self, other):
        """
        重载加法运算符（+）
        定义两个点相加的行为
        参数：
            other (Point): 另一个点对象
        返回：
            Point: 新的点，坐标为两点的坐标相加
        """
        return Point(self.x + other.x, self.y + other.y)

    def __sub__(self, other):
        """
        重载减法运算符（-）
        定义两点相减的行为
        参数：
            other (Point): 另一个点对象
        返回：
            Point: 新的点，坐标为self减去other
        """
        return Point(self.x - other.x, self.y - other.y)

    def __mul__(self, scalar):
        """
        重载乘法运算符（*）
        定义点与标量乘法的行为
        参数：
            scalar (int/float): 标量值
        返回：
            Point: 新的点，坐标为原坐标乘以标量
        """
        return Point(self.x * scalar, self.y * scalar)

    def __eq__(self, other):
        """
        重载等于运算符（==）
        判断两个点是否相等
        参数：
            other (Point): 另一个点对象
        返回：
            bool: 如果两点坐标相等返回True，否则返回False
        """
        return self.x == other.x and self.y == other.y

    def __str__(self):
        """
        重载字符串表示方法
        当使用print()或str()时自动调用
        返回：
            str: 点的字符串表示
        """
        return f"Point({self.x}, {self.y})"

    def __len__(self):
        """
        重载len()函数
        返回点到原点的距离（模长）
        返回：
            int: 点到原点的距离
        """
        return int((self.x**2 + self.y**2)**0.5)

# 使用dunder方法
p1 = Point(3, 4)
p2 = Point(1, 2)

print(f"点1: {p1}")
print(f"点2: {p2}")

# 使用重载的运算符
p3 = p1 + p2  # 调用__add__方法
print(f"和: {p3}")

p4 = p1 - p2  # 调用__sub__方法
print(f"差: {p4}")

p5 = p1 * 2  # 调用__mul__方法
print(f"缩放: {p5}")

print(f"两点相等吗？ {p1 == p2}")  # 调用__eq__方法
print(f"点到原点的距离: {len(p1)}")  # 调用__len__方法

"""
常用的Dunder方法：
- __init__: 构造方法
- __str__: 字符串表示
- __repr__: 官方字符串表示
- __add__, __sub__, __mul__, __truediv__: 算术运算符
- __eq__, __lt__, __le__, __gt__, __ge__, __ne__: 比较运算符
- __len__, __getitem__, __setitem__: 序列操作
- __call__: 使对象可调用
- __enter__, __exit__: 上下文管理器
"""

print("\n=== OOP示例结束 ===")

print("\n=== END OF OOP EXAMPLES ===")