"""
Python 字典数据结构
演示各种字典操作和技术
"""

import json
from collections import defaultdict, Counter, OrderedDict

# 1. 字典创建和基本操作
print("=== 字典创建和基本操作 ===")

# 创建字典
empty_dict = {}
person = {"name": "Alice", "age": 25, "city": "New York"}
mixed_dict = {
    "name": "Bob",
    "age": 30,
    "skills": ["Python", "Java", "SQL"],
    "active": True
}

# 从键创建字典
keys = ["name", "age", "city"]
values_dict = dict.fromkeys(keys, "Unknown")
dict_comp = {k: k.upper() for k in keys}

print(f"空字典: {empty_dict}")
print(f"人员字典: {person}")
print(f"从键创建: {values_dict}")
print(f"字典推导式: {dict_comp}")

# 2. 字典访问和修改
print("\n=== 字典访问和修改 ===")

person = {"name": "Alice", "age": 25, "city": "New York"}

# 访问值
print(f"姓名: {person['name']}")
print(f"年龄: {person.get('age')}")
print(f"不存在的键: {person.get('salary', '未提供')}")

# 修改值
person["age"] = 26
person["email"] = "alice@example.com"
print(f"修改后: {person}")

# 删除项目
removed_city = person.pop("city")
print(f"删除的城市: {removed_city}")
print(f"弹出后: {person}")

person.clear()
print(f"After clear: {person}")

# 3. Dictionary Methods
print("\n=== DICTIONARY METHODS ===")

person = {"name": "Alice", "age": 25, "city": "New York"}

# Common methods
print(f"Keys: {list(person.keys())}")
print(f"Values: {list(person.values())}")
print(f"Items: {list(person.items())}")

# Copy dictionary
person_copy = person.copy()
person_copy["name"] = "Bob"
print(f"Original: {person}")
print(f"Copy: {person_copy}")

# Update dictionary
more_info = {"email": "alice@example.com", "phone": "123-456-7890"}
person.update(more_info)
print(f"After update: {person}")

# Setdefault method
person.setdefault("country", "USA")
person.setdefault("city", "Boston")  # Won't change existing value
print(f"After setdefault: {person}")

# 4. Dictionary Comprehensions
print("\n=== DICTIONARY COMPREHENSIONS ===")

# Basic comprehension
squares = {x: x**2 for x in range(1, 6)}
print(f"Squares: {squares}")

# With condition
even_squares = {x: x**2 for x in range(1, 11) if x % 2 == 0}
print(f"Even squares: {even_squares}")

# Nested comprehension
matrix = {(i, j): i * j for i in range(1, 4) for j in range(1, 4)}
print(f"Matrix: {matrix}")

# From two lists
names = ["Alice", "Bob", "Charlie"]
ages = [25, 30, 35]
name_age = {name: age for name, age in zip(names, ages)}
print(f"Name-age dict: {name_age}")

# 5. Nested Dictionaries
print("\n=== NESTED DICTIONARIES ===")

company = {
    "name": "Tech Corp",
    "departments": {
        "Engineering": {
            "manager": "John Doe",
            "employees": 50,
            "budget": 1000000
        },
        "Marketing": {
            "manager": "Jane Smith",
            "employees": 30,
            "budget": 500000
        }
    }
}

# Access nested values
engineering = company["departments"]["Engineering"]
print(f"Engineering manager: {engineering['manager']}")
print(f"Total employees: {sum(d['employees'] for d in company['departments'].values())}")

# Modify nested values
company["departments"]["Engineering"]["budget"] = 1200000
print(f"Updated engineering budget: {company['departments']['Engineering']['budget']}")

# 6. Dictionary Views
print("\n=== DICTIONARY VIEWS ===")

person = {"name": "Alice", "age": 25, "city": "New York"}

# Create views
keys_view = person.keys()
values_view = person.values()
items_view = person.items()

print(f"Keys view: {keys_view}")
print(f"Values view: {values_view}")
print(f"Items view: {items_view}")

# Views are dynamic
person["email"] = "alice@example.com"
print(f"Keys view after modification: {keys_view}")
print(f"Values view after modification: {values_view}")
print(f"Items view after modification: {items_view}")

# 7. Dictionary Performance Analysis
print("\n=== DICTIONARY PERFORMANCE ANALYSIS ===")

import time

def measure_performance(operation_name, operation):
    start_time = time.time()
    operation()
    end_time = time.time()
    return end_time - start_time

# Create large dictionary
large_dict = {i: i**2 for i in range(100000)}
large_list = list(range(100000))

# Dictionary lookup performance
dict_time = measure_performance("Dictionary lookup",
                               lambda: large_dict.get(99999))
print(f"Dictionary lookup time: {dict_time:.8f} seconds")

# List lookup performance
list_time = measure_performance("List lookup",
                               lambda: large_list.index(99999))
print(f"List lookup time: {list_time:.8f} seconds")

# Dictionary insertion performance
def dict_insert_test():
    d = {}
    for i in range(10000):
        d[i] = i**2

# List insertion performance (with append)
def list_insert_test():
    lst = []
    for i in range(10000):
        lst.append(i)

dict_ins_time = measure_performance("Dictionary insert", dict_insert_test)
list_ins_time = measure_performance("List insert", list_insert_test)
print(f"Dictionary insert time: {dict_ins_time:.6f} seconds")
print(f"List insert time: {list_ins_time:.6f} seconds")

# 8. Dictionary Algorithms
print("\n=== DICTIONARY ALGORITHMS ===")

# Merge dictionaries
def merge_dicts(dict1, dict2):
    merged = dict1.copy()
    merged.update(dict2)
    return merged

dict1 = {"a": 1, "b": 2}
dict2 = {"b": 3, "c": 4}
merged = merge_dicts(dict1, dict2)
print(f"Merged dictionaries: {merged}")

# Find key with max value
scores = {"Alice": 85, "Bob": 92, "Charlie": 78, "David": 95}
max_score_key = max(scores, key=scores.get)
print(f"Max score: {max_score_key} with {scores[max_score_key]}")

# Sort dictionary by value
sorted_scores = dict(sorted(scores.items(), key=lambda item: item[1], reverse=True))
print(f"Sorted scores: {sorted_scores}")

# Invert dictionary
def invert_dict(d):
    return {v: k for k, v in d.items()}

original = {"a": 1, "b": 2, "c": 3}
inverted = invert_dict(original)
print(f"Original: {original}")
print(f"Inverted: {inverted}")

# 9. Counter and DefaultDict
print("\n=== COUNTER AND DEFAULTDICT ===")

from collections import defaultdict

# Count frequencies
text = "hello world hello python world python programming"
word_counts = Counter(text.split())
print(f"Word counts: {word_counts}")

# Most common words
print(f"Most common: {word_counts.most_common(3)}")

# Default dictionary
def create_default_dict():
    dd = defaultdict(int)
    data = [("a", 1), ("b", 2), ("a", 3), ("c", 4), ("b", 5)]
    for key, value in data:
        dd[key] += value
    return dd

sums = create_default_dict()
print(f"Sum by key: {dict(sums)}")

# Grouping with defaultdict
def group_by_category(data):
    groups = defaultdict(list)
    for item in data:
        groups[item["category"]].append(item["name"])
    return groups

items = [
    {"name": "Apple", "category": "Fruit"},
    {"name": "Carrot", "category": "Vegetable"},
    {"name": "Banana", "category": "Fruit"},
    {"name": "Broccoli", "category": "Vegetable"}
]

grouped = group_by_category(items)
print(f"Grouped items: {dict(grouped)}")

# 10. OrderedDict
print("\n=== ORDEREDDICT ===")

# Regular dict (Python 3.7+ preserves insertion order)
regular_dict = {"a": 1, "b": 2, "c": 3}
print(f"Regular dict: {regular_dict}")

# OrderedDict (explicit order)
ordered_dict = OrderedDict()
ordered_dict["a"] = 1
ordered_dict["c"] = 3
ordered_dict["b"] = 2
print(f"OrderedDict: {ordered_dict}")

# OrderedDict methods
ordered_dict.move_to_end("b")
print(f"After move_to_end: {ordered_dict}")

# Compare with regular dict
regular_dict_new = {}
regular_dict_new["a"] = 1
regular_dict_new["b"] = 2
regular_dict_new["c"] = 3
regular_dict_new["b"] = 4  # Updates existing key

print(f"Regular dict update: {regular_dict_new}")

# 11. Dictionary as a Cache
print("\n=== DICTIONARY AS A CACHE ===")

class SimpleCache:
    def __init__(self, max_size=100):
        self.cache = {}
        self.max_size = max_size
        self.access_count = {}

    def get(self, key):
        if key in self.cache:
            # Update access count
            self.access_count[key] = self.access_count.get(key, 0) + 1
            return self.cache[key]
        return None

    def put(self, key, value):
        if len(self.cache) >= self.max_size:
            # Remove least recently used item
            lru_key = min(self.access_count.keys(), key=self.access_count.get)
            del self.cache[lru_key]
            del self.access_count[lru_key]

        self.cache[key] = value
        self.access_count[key] = 0

    def __str__(self):
        return str(self.cache)

# Test cache
cache = SimpleCache(max_size=3)
cache.put("a", 1)
cache.put("b", 2)
cache.put("c", 3)
print(f"Cache: {cache}")

# Access items to update their counts
cache.get("a")
cache.get("b")

# Add new item (should evict least accessed)
cache.put("d", 4)
print(f"Cache after eviction: {cache}")

# 12. JSON Serialization
print("\n=== JSON SERIALIZATION ===")

# Convert dictionary to JSON
data = {
    "name": "Python Learning",
    "version": "1.0",
    "topics": ["Lists", "Dictionaries", "Functions"],
    "metadata": {
        "created": "2026-04-30",
        "author": "Claude"
    }
}

json_str = json.dumps(data, indent=2)
print(f"JSON string: {json_str}")

# Convert JSON to dictionary
parsed_data = json.loads(json_str)
print(f"Parsed data name: {parsed_data['name']}")

# Custom JSON serialization
class CustomEncoder(json.JSONEncoder):
    def default(self, obj):
        if isinstance(obj, set):
            return list(obj)
        return super().default(obj)

custom_data = {"names": {"Alice", "Bob", "Charlie"}, "version": 1.0}
custom_json = json.dumps(custom_data, cls=CustomEncoder)
print(f"Custom JSON: {custom_json}")

print("\n=== END OF DICTIONARIES EXAMPLES ===")