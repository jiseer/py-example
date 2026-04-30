"""
Python Unit Testing Examples
Demonstrates unit testing with unittest framework
"""

import unittest
import math
from datetime import datetime
from typing import List, Dict, Any

# 1. 基本单元测试
print("=== 基本单元测试 ===")

class TestMathOperations(unittest.TestCase):
    """
    测试数学运算的测试类
    继承自unittest.TestCase，提供各种测试方法
    """

    def setUp(self):
        """
        设置测试夹具
        在每个测试方法运行前执行，用于初始化测试数据
        """
        self.numbers = [1, 2, 3, 4, 5]

    def test_add(self):
        """Test addition"""
        self.assertEqual(2 + 2, 4)
        self.assertEqual(0 + 0, 0)
        self.assertEqual(-5 + 10, 5)

    def test_subtract(self):
        """Test subtraction"""
        self.assertEqual(10 - 5, 5)
        self.assertEqual(5 - 10, -5)

    def test_multiply(self):
        """Test multiplication"""
        self.assertEqual(3 * 4, 12)
        self.assertEqual(0 * 100, 0)

    def test_divide(self):
        """Test division"""
        self.assertEqual(10 / 2, 5)
        self.assertEqual(15 / 3, 5)

    def test_list_sum(self):
        """Test list sum"""
        self.assertEqual(sum(self.numbers), 15)
        self.assertEqual(sum([]), 0)

# Test class
if __name__ == '__main__':
    unittest.main(argv=['first-arg-is-ignored'], exit=False)

# 2. 使用断言进行测试
print("\n=== 使用断言进行测试 ===")

class TestAssertions(unittest.TestCase):
    """Test various assertion methods"""

    def test_assert_methods(self):
        """Different assertion methods"""
        # assertEquals
        self.assertEqual(1 + 1, 2)

        # assertTrue/False
        self.assertTrue(True)
        self.assertFalse(False)

        # assertIs/IsNot
        self.assertIs("hello", "hello")
        self.assertIsNot("hello", "world")

        # assertIn/NotIn
        self.assertIn(1, [1, 2, 3])
        self.assertNotIn(4, [1, 2, 3])

        # assertGreater/Less
        self.assertGreater(5, 3)
        self.assertLess(2, 4)

        # assertRaises
        with self.assertRaises(ZeroDivisionError):
            1 / 0

        # assertAlmostEqual
        self.assertAlmostEqual(0.1 + 0.2, 0.3, places=7)

        # assertListEqual
        self.assertListEqual([1, 2, 3], [1, 2, 3])

        # assertDictEqual
        self.assertDictEqual({"a": 1, "b": 2}, {"a": 1, "b": 2})

# 3. 测试类结构
print("\n=== 测试类结构 ===")

class Calculator:
    """Simple calculator class to test"""

    def add(self, a, b):
        return a + b

    def subtract(self, b, a):
        return b - a

    def multiply(self, a, b):
        return a * b

    def divide(self, a, b):
        if b == 0:
            raise ValueError("Cannot divide by zero")
        return a / b

class TestCalculator(unittest.TestCase):
    """Test calculator class"""

    def setUp(self):
        """Set up calculator instance"""
        self.calc = Calculator()

    def test_addition(self):
        """Test addition method"""
        self.assertEqual(self.calc.add(5, 3), 8)
        self.assertEqual(self.calc.add(-1, 1), 0)
        self.assertEqual(self.calc.add(0, 0), 0)

    def test_subtraction(self):
        """Test subtraction method"""
        self.assertEqual(self.calc.subtract(10, 5), 5)
        self.assertEqual(self.calc.subtract(5, 10), -5)

    def test_multiplication(self):
        """Test multiplication method"""
        self.assertEqual(self.calc.multiply(4, 6), 24)
        self.assertEqual(self.calc.multiply(0, 100), 0)

    def test_division(self):
        """Test division method"""
        self.assertEqual(self.calc.divide(10, 2), 5)
        with self.assertRaises(ValueError):
            self.calc.divide(10, 0)

# 4. Test Data and Fixtures
print("\n=== TEST DATA AND FIXTURES ===")

class TestDataFixtures(unittest.TestCase):
    """Test data fixtures and setup methods"""

    @classmethod
    def setUpClass(cls):
        """Class-level setup (runs once)"""
        cls.large_data = list(range(1000))
        cls.sample_users = [
            {"name": "Alice", "age": 25},
            {"name": "Bob", "age": 30},
            {"name": "Charlie", "age": 35}
        ]
        print("Class setup completed")

    def setUp(self):
        """Method-level setup (runs before each test)"""
        self.temp_data = [1, 2, 3, 4, 5]
        print("Test setup completed")

    def test_with_class_data(self):
        """Test using class data"""
        self.assertEqual(len(self.large_data), 1000)
        self.assertEqual(len(self.sample_users), 3)
        self.assertEqual(self.sample_users[0]["name"], "Alice")

    def test_with_temp_data(self):
        """Test using temporary data"""
        self.assertEqual(sum(self.temp_data), 15)
        self.temp_data.append(6)
        self.assertEqual(sum(self.temp_data), 21)

    def tearDown(self):
        """Clean up after each test"""
        self.temp_data = []
        print("Test teardown completed")

    @classmethod
    def tearDownClass(cls):
        """Class-level cleanup"""
        cls.large_data = []
        cls.sample_users = []
        print("Class cleanup completed")

# 5. Parameterized Tests
print("\n=== PARAMETERIZED TESTS ===")

import parameterized

class TestParameterized(unittest.TestCase):
    """Test parameterized test cases"""

    @parameterized.parameterized.expand([
        ("add_positive", 2, 3, 5),
        ("add_negative", -2, -3, -5),
        ("add_zero", 0, 0, 0),
        ("add_mixed", -2, 5, 3),
    ])
    def test_addition(self, name, a, b, expected):
        """Test addition with different parameters"""
        self.assertEqual(a + b, expected)

    @parameterized.parameterized.expand([
        ("sqrt_positive", 16, 4),
        ("sqrt_perfect", 25, 5),
        ("sqrt_decimal", 2, 1.41421356237),
    ])
    def test_square_root(self, name, number, expected):
        """Test square root with different parameters"""
        result = math.sqrt(number)
        self.assertAlmostEqual(result, expected, places=5)

# 6. Test Suites
print("\n=== TEST SUITES ===")

class TestMathSuite(unittest.TestCase):
    """Math test suite"""

    def test_add(self):
        self.assertEqual(1 + 1, 2)

    def test_multiply(self):
        self.assertEqual(2 * 3, 6)

class TestStringSuite(unittest.TestCase):
    """String test suite"""

    def test_upper(self):
        self.assertEqual("hello".upper(), "HELLO")

    def test_lower(self):
        self.assertEqual("WORLD".lower(), "world")

def create_test_suite():
    """Create and return a test suite"""
    suite = unittest.TestSuite()

    # Add test cases
    suite.addTest(unittest.makeSuite(TestMathSuite))
    suite.addTest(unittest.makeSuite(TestStringSuite))

    return suite

# Test runner
if __name__ == '__main__':
    runner = unittest.TextTestRunner(verbosity=2)
    suite = create_test_suite()
    runner.run(suite)

# 7. Mocking and Patching
print("\n=== MOCKING AND PATCHING ===")

from unittest.mock import Mock, patch, MagicMock

class TestMocking(unittest.TestCase):
    """Test mocking and patching"""

    def test_mock_object(self):
        """Test creating mock objects"""
        # Create mock object
        mock_obj = Mock()
        mock_obj.method.return_value = "mocked_value"

        # Call method
        result = mock_obj.method()
        self.assertEqual(result, "mocked_value")

        # Check method was called
        mock_obj.method.assert_called_once()

    def test_mock_list(self):
        """Test mock list"""
        mock_list = Mock()
        mock_list.append.return_value = None
        mock_list.extend.return_value = None

        mock_list.append("item1")
        mock_list.extend(["item2", "item3"])

        mock_list.append.assert_called_once_with("item1")
        mock_list.extend.assert_called_once_with(["item2", "item3"])

    @patch('math.sqrt')
    def test_patch_function(self, mock_sqrt):
        """Test patching a function"""
        # Configure mock
        mock_sqrt.return_value = 5

        # Call function
        result = math.sqrt(25)
        self.assertEqual(result, 5)

        # Check mock was called
        mock_sqrt.assert_called_once_with(25)

    @patch('os.path.exists')
    def test_patch_exists(self, mock_exists):
        """Test patching os.path.exists"""
        # Configure mock
        mock_exists.return_value = True

        # Call function
        result = os.path.exists("test_file.txt")
        self.assertTrue(result)

        # Check mock was called
        mock_exists.assert_called_once_with("test_file.txt")

# 8. Test Setup with Context Manager
print("\n=== TEST SETUP WITH CONTEXT MANAGER ===")

class ContextManager:
    """Context manager for testing"""

    def __init__(self):
        self.value = 0

    def __enter__(self):
        self.backup = self.value
        self.value = 100
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.value = self.backup

class TestContextManager(unittest.TestCase):
    """Test context manager usage"""

    def test_context_manager(self):
        """Test context manager"""
        with ContextManager() as cm:
            self.assertEqual(cm.value, 100)
            cm.value = 200

        # After context, value should be restored
        self.assertEqual(cm.value, 0)

# 9. Test Exception Handling
print("\n=== TEST EXCEPTION HANDLING ===")

class TestExceptionHandling(unittest.TestCase):
    """Test exception handling"""

    def test_raise_exception(self):
        """Test raising exceptions"""
        def raise_error():
            raise ValueError("Invalid value")

        with self.assertRaises(ValueError):
            raise_error()

        with self.assertRaises(ValueError) as context:
            raise_error()

        self.assertEqual(str(context.exception), "Invalid value")

    def test_multiple_exceptions(self):
        """Test multiple exception types"""
        def divide(a, b):
            if b == 0:
                raise ZeroDivisionError("Cannot divide by zero")
            if b < 0:
                raise ValueError("Negative denominator")
            return a / b

        # Test zero division
        with self.assertRaises(ZeroDivisionError):
            divide(10, 0)

        # Test negative denominator
        with self.assertRaises(ValueError):
            divide(10, -1)

        # Test successful division
        self.assertEqual(divide(10, 2), 5)

# 10. Performance Testing
print("\n=== PERFORMANCE TESTING ===")

import time

class TestPerformance(unittest.TestCase):
    """Test performance of code"""

    def test_performance_benchmark(self):
        """Test performance benchmark"""
        def slow_function():
            time.sleep(0.1)
            return "done"

        start_time = time.time()
        result = slow_function()
        end_time = time.time()

        self.assertEqual(result, "done")
        self.assertLess(end_time - start_time, 0.2)  # Should be less than 200ms

    def test_fast_operation(self):
        """Test fast operation"""
        def fast_operation():
            return sum(range(100))

        start_time = time.time()
        result = fast_operation()
        end_time = time.time()

        self.assertEqual(result, 4950)  # Sum of 0-99
        self.assertLess(end_time - start_time, 0.01)  # Should be very fast

# 11. Integration Test
print("\n=== INTEGRATION TEST ===")

class TestIntegration(unittest.TestCase):
    """Integration test example"""

    def test_data_pipeline(self):
        """Test complete data processing pipeline"""
        # Generate test data
        raw_data = [1, 2, 3, 4, 5]

        # Process data (transform)
        processed_data = [x * 2 for x in raw_data]

        # Filter data
        filtered_data = [x for x in processed_data if x > 5]

        # Aggregate data
        result = sum(filtered_data)

        # Verify result
        self.assertEqual(result, 18)  # (4*2) + (5*2) = 8 + 10 = 18

# Run all tests
if __name__ == '__main__':
    # Create test suite
    suite = unittest.TestSuite()

    # Add all test classes
    suite.addTest(unittest.makeSuite(TestMathOperations))
    suite.addTest(unittest.makeSuite(TestAssertions))
    suite.addTest(unittest.makeSuite(TestCalculator))
    suite.addTest(unittest.makeSuite(TestDataFixtures))
    suite.addTest(unittest.makeSuite(TestParameterized))
    suite.addTest(unittest.makeSuite(TestMocking))
    suite.addTest(unittest.makeSuite(TestContextManager))
    suite.addTest(unittest.makeSuite(TestExceptionHandling))
    suite.addTest(unittest.makeSuite(TestPerformance))
    suite.addTest(unittest.makeSuite(TestIntegration))

    # Run tests
    runner = unittest.TextTestRunner(verbosity=2)
    runner.run(suite)

print("\n=== END OF UNIT TESTING EXAMPLES ===")