# Python Learning Project

A comprehensive Python learning project with examples covering fundamental concepts, advanced topics, and practical applications.

## 📁 Project Structure

```
python-learning/
├── 01-basics/                    # Basic Python concepts
│   ├── basics.py                 # Variables, data types, control flow
│   └── data_types_examples.py    # Deep dive into data types
├── 02-oop/                       # Object-Oriented Programming
│   ├── oop_basics.py            # Basic OOP concepts
│   └── advanced_oop.py          # Advanced OOP patterns
├── 03-files/                    # File Handling
│   ├── file_handling.py         # Basic file operations
│   └── file_formats.py          # Different file formats
├── 04-exceptions/               # Exception Handling
│   ├── exception_handling.py    # Exception handling techniques
│   └── logging_examples.py      # Logging best practices
├── 05-functions/                # Functions and Modules
│   ├── functions.py             # Function concepts
│   └── modules.py               # Module creation and imports
├── 06-datastructures/           # Data Structures
│   ├── lists.py                 # List operations
│   ├── dictionaries.py          # Dictionary operations
│   └── other_datastructures.py  # Sets, tuples, stacks, etc.
├── 07-api/                      # API and Web
│   ├── http_requests.py         # HTTP requests
│   └── api_building.py          # Building APIs
├── 08-testing/                  # Testing
│   ├── unit_testing.py          # Unit testing with unittest
│   ├── pytest_examples.py       # Pytest framework
│   └── testing_best_practices.py # Testing best practices
├── 09-projects/                 # Real Applications
│   ├── todo_app.py             # Todo list application
│   ├── web_scraper.py          # Web scraper
│   ├── data_analyzer.py        # Data analyzer
│   └── task_scheduler.py       # Task scheduler
├── requirements.txt             # Project dependencies
└── README.md                    # This file
```

## 🚀 Getting Started

### Prerequisites
- Python 3.7 or higher
- pip package manager

### Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd python-learning
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

## 📚 Learning Path

### 1. Basics (01-basics/)
- **basics.py**: Variables, data types, operators, control flow, basic functions
- **data_types_examples.py**: Deep dive into strings, lists, tuples, dictionaries, sets

### 2. Object-Oriented Programming (02-oop/)
- **oop_basics.py**: Classes, objects, inheritance, polymorphism, encapsulation
- **advanced_oop.py**: Abstract classes, multiple inheritance, mixins, decorators, metaclasses

### 3. File Handling (03-files/)
- **file_handling.py**: Reading, writing, different file modes, context managers
- **file_formats.py**: CSV, JSON, XML, YAML, INI formats, file compression

### 4. Exception Handling (04-exceptions/)
- **exception_handling.py**: Try-except blocks, custom exceptions, exception chaining
- **logging_examples.py**: Logging configuration, different levels, file logging

### 5. Functions and Modules (05-functions/)
- **functions.py**: Function definitions, parameters, lambda, decorators, recursion
- **modules.py**: Module creation, imports, packages, patterns, best practices

### 6. Data Structures (06-datastructures/)
- **lists.py**: List operations, performance, algorithms, patterns
- **dictionaries.py**: Dict operations, performance, advanced features
- **other_datastructures.py**: Sets, tuples, queues, stacks, trees, graphs, tries

### 7. API and Web (07-api/)
- **http_requests.py**: HTTP requests, authentication, file uploads, session management
- **api_building.py**: Building REST APIs with Flask and FastAPI

### 8. Testing (08-testing/)
- **unit_testing.py**: Unit testing with unittest framework
- **pytest_examples.py**: Pytest framework features and usage
- **testing_best_practices.py**: Best practices for testing in Python

### 9. Projects (09-projects/)
- **todo_app.py**: Command-line todo application with CRUD operations
- **web_scraper.py**: Flexible web scraping application
- **data_analyzer.py**: Comprehensive data analysis and visualization tool
- **task_scheduler.py**: Flexible task scheduler with recurring tasks

## 🎯 How to Use Each Example

Each directory contains runnable Python files that demonstrate specific concepts. You can run them directly:

```bash
cd 01-basics
python basics.py
```

### Running Projects

The projects in `09-projects/` are more complex applications:

#### Todo Application
```bash
cd 09-projects
python todo_app.py add "Buy groceries" --description "Milk, eggs, bread" --priority high
python todo_app.py list
python todo_app.py stats
```

#### Web Scraper
```bash
cd 09-projects
python web_scraper.py https://example.com -o scraped_data --mode crawl
```

#### Data Analyzer
```bash
cd 09-projects
python data_analyzer.py
```

## 📝 Contributing

Feel free to contribute by:
1. Forking the repository
2. Creating your feature branch
3. Adding new examples or improving existing ones
4. Submitting a pull request

## 🔗 Additional Resources

- [Python Official Documentation](https://docs.python.org/3/)
- [Real Python](https://realpython.com/)
- [Python.org Tutorial](https://docs.python.org/3/tutorial/)
- [W3Schools Python](https://www.w3schools.com/python/)

## 📄 License

This project is for educational purposes. Feel free to use and modify the code as needed.

## 🙏 Acknowledgments

This project was created to help Python learners understand various concepts through practical examples and projects.

---

Happy Learning! 🐍✨