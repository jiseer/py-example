"""
Python Other Data Structures
Demonstrates sets, tuples, queues, stacks, trees, graphs, and more
"""

from collections import deque, defaultdict, Counter, OrderedDict
from typing import Set, Tuple, List, Dict, Any
import heapq
import json
import time

# 1. Sets
print("=== SETS ===")

# Create sets
empty_set = set()
numbers_set = {1, 2, 3, 4, 5}
from_list = set([3, 4, 5, 6, 7])
from_comprehension = {x for x in range(1, 11) if x % 2 == 0}

print(f"Empty set: {empty_set}")
print(f"Numbers set: {numbers_set}")
print(f"From list: {from_list}")
print(f"From comprehension: {from_comprehension}")

# Set operations
set1 = {1, 2, 3, 4, 5}
set2 = {4, 5, 6, 7, 8}

print(f"Set 1: {set1}")
print(f"Set 2: {set2}")
print(f"Union: {set1 | set2}")
print(f"Intersection: {set1 & set2}")
print(f"Difference: {set1 - set2}")
print(f"Symmetric difference: {set1 ^ set2}")

# Set methods
set1.add(6)
set1.discard(3)
set1.remove(4)  # Raises KeyError if not present
print(f"After modifications: {set1}")

# Check subsets and supersets
print(f"Is {set1} a subset of {set2}? {set1.issubset(set2)}")
print(f"Is {set1} a superset of {set2}? {set1.issuperset(set2)}")

# 2. Tuples
print("\n=== TUPLES ===")

# Create tuples
empty_tuple = ()
single_element = (42,)  # Note the comma for single element
tuple_from_list = tuple([1, 2, 3, 4, 5])
named_tuple_fields = ["name", "age", "city"]
Person = tuple.__new__(tuple, named_tuple_fields)  # Simplified namedtuple

print(f"Empty tuple: {empty_tuple}")
print(f"Single element: {single_element}")
print(f"From list: {tuple_from_list}")

# Tuple unpacking
coordinates = (10, 20, 30)
x, y, z = coordinates
print(f"Coordinates: x={x}, y={y}, z={z}")

# Multiple assignment
a, b, c = 1, 2, 3
print(f"a={a}, b={b}, c={c}")

# 3. Deque (Double-Ended Queue)
print("\n=== DEQUE ===")

# Create deque
d = deque([1, 2, 3, 4, 5])
d.append(6)  # Add to right
d.appendleft(0)  # Add to left
d.pop()  # Remove from right
d.popleft()  # Remove from left

print(f"Deque: {d}")

# Deque as stack and queue
stack = deque()
stack.append("A")
stack.append("B")
stack.append("C")
print(f"Stack: {stack}")
print(f"Pop: {stack.pop()}")

queue = deque()
queue.append("First")
queue.append("Second")
queue.append("Third")
print(f"Queue: {queue}")
print(f"Dequeue: {queue.popleft()}")

# Deque rotation
d = deque(range(5))
print(f"Original: {d}")
d.rotate(2)  # Rotate right by 2
print(f"Rotated right: {d}")
d.rotate(-2)  # Rotate left by 2
print(f"Rotated left: {d}")

# 4. Priority Queue using heapq
print("\n=== PRIORITY QUEUE ===")

# Create priority queue
heap = []
heapq.heappush(heap, (3, "Medium priority"))
heapq.heappush(heap, (1, "High priority"))
heapq.heappush(heap, (5, "Low priority"))

print(f"Priority queue: {heap}")
print(f"Pop: {heapq.heappop(heap)}")
print(f"After pop: {heap}")

# Using heap for k largest
numbers = [5, 3, 8, 1, 9, 2, 7]
k_largest = heapq.nlargest(3, numbers)
k_smallest = heapq.nsmallest(3, numbers)
print(f"Numbers: {numbers}")
print(f"{3} largest: {k_largest}")
print(f"{3} smallest: {k_smallest}")

# 5. OrderedDict and ChainMap
print("\n=== ORDEREDDICT AND CHAINMAP ===")

# OrderedDict
od = OrderedDict()
od["a"] = 1
od["b"] = 2
od["c"] = 3
od["b"] = 4  # Updates existing key, maintains order

print(f"OrderedDict: {od}")

# OrderedDict methods
od.move_to_end("b")
print(f"After move_to_end: {od}")

# ChainMap
from collections import ChainMap

dict1 = {"a": 1, "b": 2}
dict2 = {"c": 3, "d": 4}
dict3 = {"a": 5, "e": 6}

chain = ChainMap(dict3, dict2, dict1)
print(f"ChainMap: {chain}")
print(f"Look up 'a': {chain['a']}")  # Finds in dict3 first

# 6. NamedTuple
print("\n=== NAMEDTUPLE ===")

from collections import namedtuple

# Define namedtuple
Person = namedtuple("Person", ["name", "age", "city"])
Student = namedtuple("Student", ["name", "age", "major", "gpa"])

# Create instances
p1 = Person("Alice", 25, "New York")
s1 = Student("Bob", 20, "Computer Science", 3.8)

print(f"Person: {p1}")
print(f"Student: {s1}")

# Access fields
print(f"Name: {p1.name}")
print(f"Age: {p1.age}")

# NamedTuple as immutable
try:
    p1.name = "Charlie"
except AttributeError as e:
    print(f"Error: {e}")

# 7. DefaultDict and Counter
print("\n=== DEFAULTDICT AND COUNTER ===")

# defaultdict
dd = defaultdict(int)
data = [("a", 1), ("b", 2), ("a", 3), ("c", 4), ("b", 5)]

for key, value in data:
    dd[key] += value

print(f"DefaultDict sums: {dict(dd)}")

# Grouping with defaultdict
dd_list = defaultdict(list)
for item in data:
    dd_list[item[0]].append(item[1])

print(f"DefaultDict lists: {dict(dd_list)}")

# Counter
text = "hello world hello python world python programming"
word_counts = Counter(text.split())
print(f"Word counts: {word_counts}")

# Counter operations
print(f"Most common: {word_counts.most_common(3)}")
print(f"Total words: {sum(word_counts.values())}")

# 8. Heapq Usage Examples
print("\n=== HEAPQ USAGE EXAMPLES ===")

# Finding median of running stream
class MedianFinder:
    def __init__(self):
        self.max_heap = []  # For smaller half (negative values)
        self.min_heap = []  # For larger half

    def add_number(self, num):
        # Push to max heap (using negative for min heap)
        heapq.heappush(self.max_heap, -num)

        # Balance heaps
        if len(self.max_heap) > len(self.min_heap) + 1:
            heapq.heappush(self.min_heap, -heapq.heappop(self.max_heap))

    def find_median(self):
        if len(self.max_heap) == len(self.min_heap):
            return (-self.max_heap[0] + self.min_heap[0]) / 2
        return -self.max_heap[0]

# Test median finder
mf = MedianFinder()
numbers = [5, 15, 10, 20, 25]
for num in numbers:
    mf.add_number(num)
    print(f"Added {num}, median: {mf.find_median()}")

# 9. Tree Data Structure
print("\n=== TREE DATA STRUCTURE ===")

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

    def __str__(self):
        return str(self.val)

# Create binary tree
root = TreeNode(1)
root.left = TreeNode(2)
root.right = TreeNode(3)
root.left.left = TreeNode(4)
root.left.right = TreeNode(5)
root.right.left = TreeNode(6)
root.right.right = TreeNode(7)

# Tree traversal functions
def inorder_traversal(root):
    if not root:
        return []
    return inorder_traversal(root.left) + [root.val] + inorder_traversal(root.right)

def preorder_traversal(root):
    if not root:
        return []
    return [root.val] + preorder_traversal(root.left) + preorder_traversal(root.right)

def postorder_traversal(root):
    if not root:
        return []
    return postorder_traversal(root.left) + postorder_traversal(root.right) + [root.val]

print("Binary Tree:")
print(f"Inorder: {inorder_traversal(root)}")
print(f"Preorder: {preorder_traversal(root)}")
print(f"Postorder: {postorder_traversal(root)}")

# 10. Graph Data Structure
print("\n=== GRAPH DATA STRUCTURE ===")

class Graph:
    def __init__(self):
        self.adjacency_list = defaultdict(list)

    def add_edge(self, u, v):
        self.adjacency_list[u].append(v)
        self.adjacency_list[v].append(u)  # Undirected graph

    def dfs(self, start, visited=None):
        if visited is None:
            visited = set()
        visited.add(start)
        print(start, end=" ")

        for neighbor in self.adjacency_list[start]:
            if neighbor not in visited:
                self.dfs(neighbor, visited)

        return visited

    def bfs(self, start):
        visited = set()
        queue = deque([start])
        visited.add(start)

        while queue:
            vertex = queue.popleft()
            print(vertex, end=" ")

            for neighbor in self.adjacency_list[vertex]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)

        return visited

# Create graph
graph = Graph()
edges = [(1, 2), (1, 3), (2, 4), (2, 5), (3, 6), (3, 7)]
for u, v in edges:
    graph.add_edge(u, v)

print("Graph DFS starting from 1:")
graph.dfs(1)

print("\nGraph BFS starting from 1:")
graph.bfs(1)

# 11. Trie Data Structure
print("\n=== TRIE DATA STRUCTURE ===")

class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False

class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word):
        node = self.root
        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
        node.is_end = True

    def search(self, word):
        node = self.root
        for char in word:
            if char not in node.children:
                return False
            node = node.children[char]
        return node.is_end

    def starts_with(self, prefix):
        node = self.root
        for char in prefix:
            if char not in node.children:
                return False
            node = node.children[char]
        return True

    def get_words(self, node, prefix, result):
        if node.is_end:
            result.append(prefix)
        for char, child_node in node.children.items():
            self.get_words(child_node, prefix + char, result)

    def search_prefix(self, prefix):
        node = self.root
        for char in prefix:
            if char not in node.children:
                return []
            node = node.children[char]
        result = []
        self.get_words(node, prefix, result)
        return result

# Create and test trie
trie = Trie()
words = ["apple", "app", "apricot", "banana", "band", "bandage"]
for word in words:
    trie.insert(word)

print(f"Search 'apple': {trie.search('apple')}")
print(f"Search 'app': {trie.search('app')}")
print(f"Starts with 'ap': {trie.starts_with('ap')}")
print(f"Words with prefix 'ban': {trie.search_prefix('ban')}")

# 12. Data Structure Performance Comparison
print("\n=== DATA STRUCTURE PERFORMANCE COMPARISON ===")

def measure_operation(operation, iterations=10000):
    start_time = time.time()
    for _ in range(iterations):
        operation()
    end_time = time.time()
    return end_time - start_time

# Test list vs set membership
large_list = list(range(10000))
large_set = set(large_list)

# List membership test
def list_membership_test():
    return 9999 in large_list

# Set membership test
def set_membership_test():
    return 9999 in large_set

list_time = measure_operation(list_membership_test)
set_time = measure_operation(set_membership_test)

print(f"List membership time: {list_time:.6f} seconds")
print(f"Set membership time: {set_time:.6f} seconds")
print(f"Set is {list_time/set_time:.1f}x faster than list")

# Test dictionary vs list lookup
large_dict = {i: i**2 for i in range(10000)}

def dict_lookup_test():
    return large_dict.get(9999)

def list_index_test():
    return large_list.index(9999)

dict_time = measure_operation(dict_lookup_test)
list_index_time = measure_operation(list_index_test)

print(f"\nDictionary lookup time: {dict_time:.6f} seconds")
print(f"List index lookup time: {list_index_time:.6f} seconds")
print(f"Dictionary is {list_index_time/dict_time:.1f}x faster than list index")

print("\n=== END OF OTHER DATA STRUCTURES EXAMPLES ===")