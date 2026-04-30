"""
Python Testing Best Practices
Demonstrates best practices for testing in Python
"""

import unittest
import pytest
import tempfile
import shutil
import os
from unittest.mock import Mock, patch, MagicMock
from datetime import datetime
from typing import List, Dict, Optional

# 1. Test Organization Structure
print("=== TEST ORGANIZATION STRUCTURE ===")

class TestOrganization:
    """Demonstrates test organization best practices"""

    # Example of well-organized test methods
    def test_given_valid_input_when_function_called_then_expected_result(self):
        """Given-When-Then style test naming"""
        # Given
        input_data = "valid_input"

        # When
        result = self.process_input(input_data)

        # Then
        self.assertEqual(result, "expected_result")

    def test_given_invalid_input_when_function_called_then_raise_exception(self):
        """Test for exception handling"""
        # Given
        input_data = "invalid_input"

        # When & Then
        with self.assertRaises(ValueError):
            self.process_input(input_data)

    def process_input(self, data: str) -> str:
        """Helper function for testing"""
        return f"processed_{data}"

# 2. Test Coverage
print("\n=== TEST COVERAGE ===")

import coverage
from coverage import Coverage

def demonstrate_test_coverage():
    """Demonstrate test coverage measurement"""
    # Create coverage object
    cov = Coverage()

    # Start coverage measurement
    cov.start()

    # Run tests or code
    def example_function():
        """Example function to test"""
        return 42

    # Test the function
    assert example_function() == 42

    # Stop coverage measurement
    cov.stop()

    # Save coverage report
    cov.save()

    # Generate HTML report
    cov.html_report(directory="coverage_report")

    print("Coverage report generated in coverage_report/ directory")

# 3. Mocking Best Practices
print("\n=== MOCKING BEST PRACTICES ===")

class MockingBestPractices:
    """Demonstrates proper mocking techniques"""

    def test_external_api_call(self):
        """Test external API call with proper mocking"""
        # Create mock for external API
        mock_api = Mock()
        mock_api.get_data.return_value = {"status": "success", "data": [1, 2, 3]}

        # Call function that uses external API
        result = self.use_external_api(mock_api)

        # Verify results
        self.assertEqual(result, [1, 2, 3])
        mock_api.get_data.assert_called_once()

    def test_database_operations(self):
        """Test database operations with mocking"""
        mock_db = Mock()
        mock_db.query.return_value = [{"id": 1, "name": "Alice"}]
        mock_db.insert.return_value = True

        # Test query
        result = self.query_database(mock_db)
        self.assertEqual(len(result), 1)

        # Test insert
        self.insert_data(mock_db)
        mock_db.insert.assert_called_once()

    def use_external_api(self, api_client):
        """Example function using external API"""
        response = api_client.get_data()
        return response.get("data", [])

    def query_database(self, db_client):
        """Example function querying database"""
        return db_client.query("SELECT * FROM users")

    def insert_data(self, db_client):
        """Example function inserting data"""
        return db_client.insert("INSERT INTO users (name) VALUES ('Alice')")

# 4. Test Data Management
print("\n=== TEST DATA MANAGEMENT ===")

class TestDataManagement:
    """Demonstrates test data management best practices"""

    def setup_method(self):
        """Setup test data for each test"""
        self.test_users = [
            {"id": 1, "name": "Alice", "email": "alice@example.com"},
            {"id": 2, "name": "Bob", "email": "bob@example.com"}
        ]

    def test_user_data(self):
        """Test with prepared data"""
        assert len(self.test_users) == 2
        assert self.test_users[0]["name"] == "Alice"

    def test_with_factory(self):
        """Test with factory pattern"""
        user_factory = UserFactory()
        user = user_factory.create_user("Charlie", "charlie@example.com")

        assert user["name"] == "Charlie"
        assert user["email"] == "charlie@example.com"
        assert "id" in user

class UserFactory:
    """Factory for creating test users"""
    def __init__(self):
        self.next_id = 1

    def create_user(self, name: str, email: str) -> Dict:
        """Create a test user"""
        user = {
            "id": self.next_id,
            "name": name,
            "email": email,
            "created_at": datetime.utcnow().isoformat()
        }
        self.next_id += 1
        return user

# 5. Integration Testing
print("\n=== INTEGRATION TESTING ===")

class TestIntegration:
    """Integration test examples"""

    def test_user_flow(self):
        """Test complete user workflow"""
        # Setup
        user_service = UserService()
        database = MockDatabase()

        # Create user
        user = user_service.create_user("Alice", "alice@example.com")
        assert user["name"] == "Alice"

        # Store user
        database.save_user(user)

        # Retrieve user
        retrieved_user = database.get_user(user["id"])
        assert retrieved_user["name"] == "Alice"

class MockDatabase:
    """Mock database for integration tests"""
    def __init__(self):
        self.users = {}

    def save_user(self, user):
        self.users[user["id"]] = user

    def get_user(self, user_id):
        return self.users.get(user_id)

class UserService:
    """User service for integration testing"""
    def create_user(self, name, email):
        return {
            "id": 1,
            "name": name,
            "email": email
        }

# 6. Performance Testing
print("\n=== PERFORMANCE TESTING ===")

import time

class TestPerformance:
    """Performance test examples"""

    def benchmark_function(self, func, iterations=1000):
        """Benchmark a function"""
        times = []
        for _ in range(iterations):
            start = time.time()
            func()
            end = time.time()
            times.append(end - start)

        avg_time = sum(times) / len(times)
        min_time = min(times)
        max_time = max(times)

        return {
            "avg": avg_time,
            "min": min_time,
            "max": max_time
        }

    def test_fast_function(self):
        """Test fast function performance"""
        def fast_func():
            return sum(range(100))

        perf = self.benchmark_function(fast_func)
        print(f"Fast function performance: {perf}")
        assert perf["avg"] < 0.01  # Should be very fast

    def test_slow_function(self):
        """Test slow function performance"""
        def slow_func():
            time.sleep(0.1)
            return "done"

        perf = self.benchmark_function(slow_func, iterations=10)
        print(f"Slow function performance: {perf}")
        assert 0.09 < perf["avg"] < 0.11  # Should be around 100ms

# 7. Property-Based Testing
print("\n=== PROPERTY-BASED TESTING ===")

import hypothesis
from hypothesis import given, strategies as st

class TestPropertyBased:
    """Property-based testing examples"""

    @given(st.lists(st.integers(), min_size=1))
    def test_list_sort_property(self, data):
        """Property: sorting a list maintains all elements"""
        original = data.copy()
        sorted_data = sorted(data)

        # Check that all elements are present
        assert len(sorted_data) == len(original)
        assert set(sorted_data) == set(original)

    @given(st.text())
    def test_text_upper_lower_property(self, text):
        """Property: upper of lower should be original"""
        assert text.upper().lower() == text

    @given(st.integers(), st.integers())
    def test_addition_property(self, a, b):
        """Property: addition is commutative"""
        assert a + b == b + a

# 8. Test Configuration
print("\n=== TEST CONFIGURATION ===")

class TestConfiguration:
    """Test configuration examples"""

    @pytest.fixture(scope="session")
    def test_config(self):
        """Test configuration fixture"""
        return {
            "database": {
                "host": "localhost",
                "port": 5432,
                "name": "test_db"
            },
            "api": {
                "base_url": "https://api.test.com",
                "timeout": 30
            }
        }

    def test_with_config(self, test_config):
        """Test using configuration"""
        assert test_config["database"]["host"] == "localhost"
        assert test_config["api"]["timeout"] == 30

# 9. Error Testing
print("\n=== ERROR TESTING ===")

class TestErrorHandling:
    """Error handling test examples"""

    def test_specific_exception(self):
        """Test for specific exception type"""
        def divide(a, b):
            if b == 0:
                raise ZeroDivisionError("Cannot divide by zero")
            return a / b

        with self.assertRaises(ZeroDivisionError):
            divide(10, 0)

        with self.assertRaises(ZeroDivisionError) as context:
            divide(10, 0)

        self.assertEqual(str(context.exception), "Cannot divide by zero")

    def test_multiple_error_cases(self):
        """Test multiple error cases"""
        def validate_input(value):
            if not isinstance(value, int):
                raise TypeError("Value must be integer")
            if value < 0:
                raise ValueError("Value cannot be negative")
            if value > 100:
                raise ValueError("Value cannot exceed 100")

        # Test type error
        with self.assertRaises(TypeError):
            validate_input("not an integer")

        # Test negative value
        with self.assertRaises(ValueError):
            validate_input(-1)

        # Test large value
        with self.assertRaises(ValueError):
            validate_input(101)

        # Valid input should work
        self.assertEqual(validate_input(50), None)

# 10. Test Data Privacy
print("\n=== TEST DATA PRIVACY ===")

class TestDataPrivacy:
    """Test data privacy examples"""

    def anonymize_user_data(self, user_data):
        """Anonymize user data for tests"""
        sensitive_fields = ["password", "credit_card", "ssn"]
        anonymized = user_data.copy()

        for field in sensitive_fields:
            if field in anonymized:
                anonymized[field] = "***REDACTED***"

        return anonymized

    def test_data_anonymization(self):
        """Test data anonymization"""
        user_data = {
            "name": "Alice",
            "email": "alice@example.com",
            "password": "secret123",
            "credit_card": "1234-5678-9012-3456"
        }

        anonymized = self.anonymize_user_data(user_data)

        # Sensitive fields should be redacted
        self.assertEqual(anonymized["password"], "***REDACTED***")
        self.assertEqual(anonymized["credit_card"], "***REDACTED***")

        # Non-sensitive fields should remain
        self.assertEqual(anonymized["name"], "Alice")
        self.assertEqual(anonymized["email"], "alice@example.com")

# 11. Test Documentation
print("\n=== TEST DOCUMENTATION ===")

class TestDocumentation:
    """Test documentation examples"""

    def test_function_with_docstring(self):
        """Example test with clear documentation"""
        """
        Test the add function with various inputs.

        This test verifies that the add function correctly handles:
        - Positive numbers
        - Negative numbers
        - Zero
        - Mixed positive and negative numbers
        """
        assert add(2, 3) == 5
        assert add(-1, 5) == 4
        assert add(0, 0) == 0
        assert add(-2, -3) == -5

    def add(self, a, b):
        """Simple addition function"""
        return a + b

# 12. Test Independence
print("\n=== TEST INDEPENDENCE ===")

class TestIndependence:
    """Test independence examples"""

    def test_one(self):
        """Test that doesn't depend on others"""
        result = self.calculate_sum([1, 2, 3])
        assert result == 6

    def test_two(self):
        """Another independent test"""
        result = self.calculate_product([2, 3, 4])
        assert result == 24

    def test_three(self):
        """Third independent test"""
        result = self.calculate_average([10, 20, 30])
        assert result == 20

    def calculate_sum(self, numbers):
        return sum(numbers)

    def calculate_product(self, numbers):
        result = 1
        for num in numbers:
            result *= num
        return result

    def calculate_average(self, numbers):
        return sum(numbers) / len(numbers)

# Run the demonstration
if __name__ == "__main__":
    print("\n=== TESTING BEST PRACTICES DEMONSTRATION ===")

    # Create test suite
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()

    # Add test classes
    test_classes = [
        TestOrganization,
        MockingBestPractices,
        TestDataManagement,
        TestIntegration,
        TestPerformance,
        TestErrorHandling,
        TestDataPrivacy,
        TestIndependence
    ]

    for test_class in test_classes:
        tests = loader.loadTestsFromTestCase(test_class)
        suite.addTests(tests)

    # Run tests
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)

    print(f"\nTests run: {result.testsRun}")
    print(f"Failures: {len(result.failures)}")
    print(f"Errors: {len(result.errors)}")

    if result.failures:
        print("\nFailures:")
        for test, traceback in result.failures:
            print(f"- {test}: {traceback}")

    if result.errors:
        print("\nErrors:")
        for test, traceback in result.errors:
            print(f"- {test}: {traceback}")

print("\n=== END OF TESTING BEST PRACTICES ===")