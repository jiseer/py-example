---
name: Python学习项目文档
description: 包含实践示例和应用的Python学习项目综合文档
type: project
---

# Python学习项目文档

## 项目概述

这是一个综合性的Python学习项目，涵盖基础概念、高级主题和实际应用。项目结构从基础Python概念到实际应用的渐进式学习路径。

## 项目结构

项目在`python-learning/`目录中组织如下：

```
python-learning/
├── 01-basics/                    # Python基础概念
│   ├── basics.py                 # 变量、数据类型、控制流
│   └── data_types_examples.py    # 数据类型深度解析
├── 02-oop/                       # 面向对象编程
│   ├── oop_basics.py            # 基础OOP概念
│   └── advanced_oop.py          # 高级OOP模式
├── 03-files/                    # 文件处理（注意：存在于README中但实际文件不存在）
│   ├── file_handling.py         # 基础文件操作
│   └── file_formats.py          # 不同文件格式
├── 04-exceptions/               # 异常处理
│   ├── exception_handling.py    # 异常处理技术
│   └── logging_examples.py      # 日志最佳实践
├── 05-functions/                # 函数和模块
│   ├── functions.py             # 函数概念
│   └── modules.py               # 模块创建和导入
├── 06-datastructures/           # 数据结构
│   ├── lists.py                 # 列表操作
│   └── other_datastructures.py  # 集合、元组、栈等
├── 07-api/                      # API和网络
│   ├── http_requests.py         # HTTP请求
│   └── api_building.py          # 构建API
├── 08-testing/                  # 测试
│   ├── unit_testing.py          # 使用unittest的单元测试
│   ├── pytest_examples.py       # Pytest框架
│   └── testing_best_practices.py # 测试最佳实践
└── 09-projects/                 # 实际应用
    ├── todo_app.py             # 待办事项列表应用
    ├── web_scraper.py          # 网页抓取器
    ├── data_analyzer.py        # 数据分析器
    └── task_scheduler.py       # 任务调度器
```

## 主要特性

### 1. 渐进式学习路径
- **基础**: 变量、数据类型、控制流、运算符
- **面向对象**: 类、继承、多态、高级模式
- **文件**: 文件处理、不同文件格式、压缩
- **异常**: 错误处理、自定义异常、日志
- **函数**: 函数定义、装饰器、模块
- **数据结构**: 列表、字典、集合、树、图
- **API**: HTTP请求、REST API构建
- **测试**: 单元测试、pytest、最佳实践
- **项目**: 实际应用

### 2. 实用示例
每个模块包含：
- 中文注释的清晰解释
- 可运行的示例
- 最佳实践演示
- 性能考虑

### 3. 实际应用
四个完整项目：
- **待办事项应用**: 具有CRUD操作、优先级、统计的CLI应用
- **网页抓取器**: 具有多模式（单页面、爬取）的灵活抓取器
- **数据分析器**: 数据分析和可视化工具
- **任务调度器**: 具有类cron语法的重复任务调度器

## 开发环境

### 前置要求
- Python 3.7或更高版本
- pip包管理器

### 设置
```bash
cd python-learning
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 主要依赖
- **Web框架**: Flask, FastAPI, uvicorn
- **数据处理**: pandas, numpy, matplotlib, seaborn
- **测试**: pytest, pytest-cov, hypothesis
- **网页抓取**: requests, beautifulsoup4, selenium
- **数据库**: SQLAlchemy, psycopg2-binary
- **CLI工具**: click, rich, prompt-toolkit
- **开发工具**: black, flake8, mypy, isort

## 代码风格和约定

### 文件结构
- 每个文件以中文docstring开头，解释目的
- 使用注释清晰分离概念
- 全程使用类型提示
- 遵循PEP 8的命名约定

### 使用模式
- **基于类的方法**用于应用（TodoApp、WebScraper）
- **上下文管理器**用于文件操作
- **类型提示**用于更好的代码文档
- **参数解析**使用argparse
- **JSON存储**用于数据持久化
- **日志**用于调试和监控

## 运行示例

### 基础示例
```bash
cd 01-basics
python basics.py
python data_types_examples.py
```

### 高级示例
```bash
cd 02-oop
python oop_basics.py
python advanced_oop.py
```

### 项目
```bash
# 待办事项应用
cd 09-projects
python todo_app.py add "购买杂货" --description "牛奶、鸡蛋、面包" --priority high
python todo_app.py list
python todo_app.py stats

# 网页抓取器
python web_scraper.py https://example.com -o scraped_data --mode crawl

# 数据分析器
python data_analyzer.py

# 任务调度器
python task_scheduler.py --task "echo Hello" --schedule "*/5 * * * *"
```

## 测试

项目包含全面的测试示例：

```bash
# 运行所有测试
cd 08-testing
python -m pytest

# 运行覆盖率测试
python -m pytest --cov=.

# 特定测试文件
python unit_testing.py
python pytest_examples.py
```

## 开发工作流

### 代码质量工具
```bash
# Format code
black python-learning/

# Check style
flake8 python-learning/

# Type checking
mypy python-learning/

# Sort imports
isort python-learning/
```

### 添加新示例
1. 在适当目录中创建新文件
2. 包含中文docstring
3. 遵循现有模式和约定
4. 如需要添加到README.md

## 常见模式和工具

### 文件操作
- 带错误检查的JSON文件处理
- 使用pandas进行CSV读写
- 文件压缩和解压缩
- 资源管理的上下文管理器

### API开发
- 使用Flask/FastAPI构建REST API
- 带会话管理的HTTP客户端
- JWT认证
- CORS处理

### 数据处理
- 使用pandas的DataFrame操作
- 使用matplotlib/seaborn的数据可视化
- 统计分析
- 数据清洗和转换

### CLI应用
- 使用argparse的命令行参数解析
- Rich终端输出格式化
- 使用tqdm的进度条
- 使用prompt-toolkit的交互式提示

## 性能考虑

- 在适当的地方使用列表推导式而不是for循环
- 利用内置函数和库
- 为大型数据集实现延迟加载
- 使用生成器提高内存效率
- 使用line_profiler分析代码瓶颈

## 安全实践

- 输入验证和清理
- 使用bcrypt进行安全密码哈希
- 使用python-dotenv管理环境变量
- 使用SQLAlchemy ORM防止SQL注入
- Web应用的HTTPS强制执行

## 贡献

1. 遵循现有的代码风格和结构
2. 包含中文的完整docstring
3. 为新功能添加测试
4. 根据需要更新文档
5. 确保所有示例都可以运行

## 资源

- Python官方文档: https://docs.python.org/3/
- Real Python: https://realpython.com/
- PEP 8风格指南: https://www.python.org/dev/peps/pep-0008/
- Python测试文档: https://docs.pytest.org/

---

此CLAUDE.md文件提供了Python学习项目的全面概述，包括其结构、模式和最佳实践。在处理或扩展项目时，请以此作为参考。