"""
Python Lists Data Structure
Demonstrates various list operations and techniques
"""

import random
import time

# 1. 列表创建和基本操作
print("=== 列表创建和基本操作 ===")

# Create lists
empty_list = []
numbers = [1, 2, 3, 4, 5]
mixed = [1, "hello", 3.14, True, [1, 2]]
range_list = list(range(10))
squares = [x**2 for x in range(1, 6)]

print(f"Empty list: {empty_list}")
print(f"Numbers: {numbers}")
print(f"Mixed list: {mixed}")
print(f"Range list: {range_list}")
print(f"Squares: {squares}")

# 2. 列表访问和切片
print("\n=== 列表访问和切片 ===")

numbers = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

# Index access
print(f"First element: {numbers[0]}")
print(f"Last element: {numbers[-1]}")
print(f"Fifth element: {numbers[4]}")
print(f"Second last element: {numbers[-2]}")

# Slicing
print(f"First 3 elements: {numbers[:3]}")
print(f"Elements 2-5: {numbers[2:5]}")
print(f"All elements except first: {numbers[1:]}")
print(f"Every other element: {numbers[::2]}")
print(f"Reverse list: {numbers[::-1]}")

# 3. 列表修改方法
print("\n=== 列表修改方法 ===")

fruits = ["apple", "banana", "cherry"]
print(f"Original fruits: {fruits}")

# Add elements
fruits.append("orange")
print(f"After append: {fruits}")

fruits.insert(1, "grape")
print(f"After insert: {fruits}")

# Extend with list
more_fruits = ["pear", "kiwi"]
fruits.extend(more_fruits)
print(f"After extend: {fruits}")

# Remove elements
fruits.remove("banana")
print(f"After remove: {fruits}")

popped = fruits.pop()
print(f"Popped element: {popped}")
print(f"After pop: {fruits}")

# Sort and reverse
fruits.sort()
print(f"After sort: {fruits}")

fruits.reverse()
print(f"After reverse: {fruits}")

# 4. 列表推导式
print("\n=== 列表推导式 ===")

# Basic comprehension
numbers = range(1, 11)
squares = [x**2 for x in numbers]
print(f"Squares: {squares}")

# With condition
evens = [x for x in numbers if x % 2 == 0]
print(f"Even numbers: {evens}")

# With else
squares_info = ["even" if x % 2 == 0 else "odd" for x in numbers]
print(f"Odd/Even: {squares_info}")

# Nested comprehensions
matrix = [[i + j * 10 for i in range(1, 4)] for j in range(3)]
print(f"Matrix: {matrix}")

# Flatten matrix
flat = [item for row in matrix for item in row]
print(f"Flattened: {flat}")

# 5. 列表方法和函数
print("\n=== 列表方法和函数 ===")

numbers = [3, 1, 4, 1, 5, 9, 2, 6, 5, 3, 5]

print(f"Original numbers: {numbers}")

# Common methods
print(f"Count of 5: {numbers.count(5)}")
print(f"Index of first 1: {numbers.index(1)}")

# Statistical functions
print(f"Length: {len(numbers)}")
print(f"Sum: {sum(numbers)}")
print(f"Min: {min(numbers)}")
print(f"Max: {max(numbers)}")
print(f"Average: {sum(numbers) / len(numbers):.2f}")

# 6. Searching in Lists
print("\n=== SEARCHING IN LISTS ===")

numbers = [1, 3, 5, 7, 9, 11, 13, 15]

# Linear search
def linear_search(lst, target):
    for i, item in enumerate(lst):
        if item == target:
            return i
    return -1

# Binary search
def binary_search(lst, target):
    left, right = 0, len(lst) - 1
    while left <= right:
        mid = (left + right) // 2
        if lst[mid] == target:
            return mid
        elif lst[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1

print(f"Numbers: {numbers}")
print(f"Linear search for 7: {linear_search(numbers, 7)}")
print(f"Binary search for 11: {binary_search(numbers, 11)}")

# 7. Sorting Lists
print("\n=== SORTING LISTS ===")

numbers = [64, 34, 25, 12, 22, 11, 90]
print(f"Unsorted: {numbers}")

# Sort in place
numbers_copy1 = numbers.copy()
numbers_copy1.sort()
print(f"Sorted ascending: {numbers_copy1}")

numbers_copy2 = numbers.copy()
numbers_copy2.sort(reverse=True)
print(f"Sorted descending: {numbers_copy2}")

# Sorted function
numbers_copy3 = numbers.copy()
sorted_numbers = sorted(numbers_copy3)
print(f"Sorted function: {sorted_numbers}")

# Custom sort
students = [("Alice", 85), ("Bob", 72), ("Charlie", 91), ("David", 78)]
students_sorted = sorted(students, key=lambda x: x[1])
print(f"Students sorted by score: {students_sorted}")

# 8. 列表性能分析
print("\n=== 列表性能分析 ===")

def measure_performance(operation_name, operation):
    start_time = time.time()
    operation()
    end_time = time.time()
    return end_time - start_time

# Create large list
large_list = list(range(100000))
print(f"Large list size: {len(large_list)}")

# Append performance
append_time = measure_performance("Append 1000 items",
                                lambda: [large_list.append(i) for i in range(1000)])
print(f"Append time: {append_time:.4f} seconds")

# Insert performance (at beginning)
insert_time = measure_performance("Insert 100 items at beginning",
                                lambda: [large_list.insert(0, i) for i in range(100)])
print(f"Insert time: {insert_time:.4f} seconds")

# Pop performance
pop_time = measure_performance("Pop 100 items from end",
                            lambda: [large_list.pop() for _ in range(100)])
print(f"Pop time: {pop_time:.4f} seconds")

# List comprehensions vs for loops
def comprehension_test():
    return [x**2 for x in range(10000)]

def loop_test():
    result = []
    for x in range(10000):
        result.append(x**2)
    return result

comp_time = measure_performance("List comprehension", comprehension_test)
loop_time = measure_performance("For loop", loop_test)
print(f"Comprehension time: {comp_time:.4f} seconds")
print(f"For loop time: {loop_time:.4f} seconds")

# 9. List Patterns and Algorithms
print("\n=== LIST PATTERNS AND ALGORITHMS ===")

# Remove duplicates
def remove_duplicates(lst):
    return list(dict.fromkeys(lst))

numbers = [1, 2, 2, 3, 4, 4, 4, 5]
unique = remove_duplicates(numbers)
print(f"Original: {numbers}")
print(f"No duplicates: {unique}")

# Rotate list
def rotate_left(lst, n):
    return lst[n:] + lst[:n]

def rotate_right(lst, n):
    return lst[-n:] + lst[:-n]

numbers = [1, 2, 3, 4, 5]
print(f"Original: {numbers}")
print(f"Rotate left by 2: {rotate_left(numbers, 2)}")
print(f"Rotate right by 2: {rotate_right(numbers, 2)}")

# Merge two sorted lists
def merge_sorted_lists(list1, list2):
    merged = []
    i, j = 0, 0
    while i < len(list1) and j < len(list2):
        if list1[i] < list2[j]:
            merged.append(list1[i])
            i += 1
        else:
            merged.append(list2[j])
            j += 1
    merged.extend(list1[i:])
    merged.extend(list2[j:])
    return merged

list1 = [1, 3, 5, 7]
list2 = [2, 4, 6, 8]
merged = merge_sorted_lists(list1, list2)
print(f"Merged sorted lists: {merged}")

# 10. 列表栈和队列操作
print("\n=== 列表栈和队列操作 ===")

# Stack operations (LIFO)
stack = []
stack.append("A")
stack.append("B")
stack.append("C")
print(f"Stack: {stack}")
print(f"Pop: {stack.pop()}")
print(f"Stack after pop: {stack}")

# Queue operations (FIFO)
queue = []
queue.append("First")
queue.append("Second")
queue.append("Third")
print(f"\nQueue: {queue}")
print(f"Dequeue: {queue.pop(0)}")
print(f"Queue after dequeue: {queue}")

# Efficient queue using collections.deque (simulated)
class SimpleDeque:
    def __init__(self):
        self.items = []

    def append(self, item):
        self.items.append(item)

    def appendleft(self, item):
        self.items.insert(0, item)

    def pop(self):
        return self.items.pop()

    def popleft(self):
        return self.items.pop(0)

    def __str__(self):
        return str(self.items)

deque = SimpleDeque()
deque.append("A")
deque.append("B")
deque.appendleft("C")
print(f"\nDeque: {deque}")
print(f"Pop: {deque.pop()}")
print(f"Popleft: {deque.popleft()}")
print(f"Final deque: {deque}")

# 11. List as a Database
print("\n=== LIST AS A DATABASE ===")

# Simple in-memory database
class ListDatabase:
    def __init__(self):
        self.data = []

    def insert(self, record):
        self.data.append(record)

    def select_all(self):
        return self.data.copy()

    def select_where(self, **conditions):
        results = []
        for record in self.data:
            match = True
            for key, value in conditions.items():
                if key not in record or record[key] != value:
                    match = False
                    break
            if match:
                results.append(record)
        return results

    def delete_where(self, **conditions):
        self.data = [r for r in self.data if not all(
            r.get(key) == value for key, value in conditions.items()
        )]

    def update_where(self, updates, **conditions):
        for record in self.data:
            if all(record.get(key) == value for key, value in conditions.items()):
                record.update(updates)

# Test the database
db = ListDatabase()

# Insert records
db.insert({"id": 1, "name": "Alice", "age": 25, "city": "New York"})
db.insert({"id": 2, "name": "Bob", "age": 30, "city": "Chicago"})
db.insert({"id": 3, "name": "Charlie", "age": 25, "city": "Los Angeles"})

print("All records:")
for record in db.select_all():
    print(f"  {record}")

# Select with conditions
print("\nRecords where age=25:")
for record in db.select_where(age=25):
    print(f"  {record}")

# Update records
db.update_where({"age": 26}, age=25)
print("\nAfter updating age=25 to 26:")
for record in db.select_all():
    print(f"  {record}")

# Delete records
db.delete_where(city="Chicago")
print("\nAfter deleting record from Chicago:")
for record in db.select_all():
    print(f"  {record}")

print("\n=== END OF LISTS EXAMPLES ===")