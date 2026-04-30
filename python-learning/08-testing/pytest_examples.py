"""
Python Pytest Examples
Demonstrates testing with pytest framework
"""

import pytest
import math
import json
import tempfile
import os
from typing import List, Dict

# 1. Basic Pytest Tests
print("=== BASIC PYTEST TESTS ===")

def test_basic_assertions():
    """Basic assertions"""
    assert 1 + 1 == 2
    assert 10 - 5 == 5
    assert 3 * 4 == 12
    assert 10 / 2 == 5

def test_list_operations():
    """List operations"""
    numbers = [1, 2, 3, 4, 5]
    assert len(numbers) == 5
    assert sum(numbers) == 15
    assert 3 in numbers
    assert numbers[:3] == [1, 2, 3]

# Run: pytest basic_pytest.py -v

# 2. Pytest Fixtures
print("\n=== PYTEST FIXTURES ===")

@pytest.fixture
def sample_data():
    """Fixture providing sample data"""
    return {
        "users": [
            {"id": 1, "name": "Alice", "email": "alice@example.com"},
            {"id": 2, "name": "Bob", "email": "bob@example.com"}
        ],
        "posts": [
            {"id": 1, "title": "Hello", "author_id": 1},
            {"id": 2, "title": "World", "author_id": 2}
        ]
    }

def test_user_count(sample_data):
    """Test with fixture data"""
    assert len(sample_data["users"]) == 2

def test_post_count(sample_data):
    """Test with fixture data"""
    assert len(sample_data["posts"]) == 2

@pytest.fixture
def temp_file():
    """Fixture for temporary file"""
    with tempfile.NamedTemporaryFile(mode='w', delete=False) as f:
        f.write("test content")
        temp_path = f.name

    yield temp_path

    # Cleanup
    os.unlink(temp_path)

def test_temp_file(temp_file):
    """Test with temporary file"""
    with open(temp_file, 'r') as f:
        content = f.read()
    assert content == "test content"

# 3. Pytest Markers
print("\n=== PYTEST MARKERS ===")

@pytest.mark.slow
def test_slow_operation():
    """Marked as slow test"""
    import time
    time.sleep(0.1)
    assert True

@pytest.mark.fast
def test_fast_operation():
    """Marked as fast test"""
    assert True

@pytest.mark.parametrize("input,expected", [
    (2, 4),
    (3, 9),
    (4, 16),
    (5, 25)
])
def test_square(input, expected):
    """Parametrized test"""
    assert input ** 2 == expected

@pytest.mark.parametrize("a,b,result", [
    (1, 2, 3),
    (5, 7, 12),
    (-1, 5, 4)
], ids=["add_1_2", "add_5_7", "add_neg_1_5"])
def test_addition(a, b, result):
    """Parametrized test with custom IDs"""
    assert a + b == result

# Run: pytest pytest_examples.py -m "fast" -v
# Run: pytest pytest_examples.py -m "not slow" -v
# Run: pytest pytest_examples.py -v

# 4. Pytest Fixtures with Scope
print("\n=== PYTEST FIXTURES WITH SCOPE ===")

@pytest.fixture(scope="module")
def module_data():
    """Module-level fixture"""
    print("Setting up module data")
    data = {"value": 100}
    return data

@pytest.fixture(scope="session")
def session_data():
    """Session-level fixture"""
    print("Setting up session data")
    return {"count": 0}

def test_module_fixture(module_data):
    """Test using module fixture"""
    assert module_data["value"] == 100

def test_session_fixture(session_data):
    """Test using session fixture"""
    session_data["count"] += 1
    assert session_data["count"] == 1

# 5. Pytest Mocking
print("\n=== PYTEST MOCKING ===")

from unittest.mock import Mock, patch, MagicMock

def test_mock_object():
    """Test with mock object"""
    mock_obj = Mock()
    mock_obj.method.return_value = "mocked_result"

    result = mock_obj.method()
    assert result == "mocked_result"
    mock_obj.method.assert_called_once()

@patch('math.sqrt')
def test_sqrt_mock(mock_sqrt):
    """Test with patched function"""
    mock_sqrt.return_value = 5

    result = math.sqrt(25)
    assert result == 5
    mock_sqrt.assert_called_once_with(25)

@patch('os.path.exists')
def test_file_exists_mock(mock_exists):
    """Test with patched os.path.exists"""
    mock_exists.return_value = True

    result = os.path.exists("test.txt")
    assert result is True
    mock_exists.assert_called_once_with("test.txt")

# 6. Pytest Parametrize with Lists
print("\n=== PYTEST PARAMETRIZE WITH LISTS ===")

test_data = [
    ([1, 2, 3], 6),
    ([1, 2, 3, 4], 10),
    ([], 0),
    ([-1, 0, 1], 0)
]

@pytest.mark.parametrize("input_list,expected_sum", test_data)
def test_list_sum(input_list, expected_sum):
    """Test list sum with parametrized data"""
    assert sum(input_list) == expected_sum

# 7. Pytest Fixtures with Dependencies
print("\n=== PYTEST FIXTURES WITH DEPENDENCIES ===")

@pytest.fixture
def base_data():
    """Base fixture"""
    return {"base": "value"}

@pytest.fixture
def extended_data(base_data):
    """Fixture that depends on another fixture"""
    extended = base_data.copy()
    extended.update({"extended": "value"})
    return extended

def test_extended_data(extended_data):
    """Test with dependent fixture"""
    assert extended_data["base"] == "value"
    assert extended_data["extended"] == "value"

# 8. Pytest.raises Context Manager
print("\n=== PYTEST RAISES CONTEXT MANAGER ===")

def test_divide_by_zero():
    """Test division by zero"""
    with pytest.raises(ZeroDivisionError):
        1 / 0

def test_value_error():
    """Test ValueError"""
    def raise_value_error():
        raise ValueError("Test error")

    with pytest.raises(ValueError, match="Test error"):
        raise_value_error()

# 9. Pytest Configuration (conftest.py)
print("\n=== PYTEST CONFIGURATION ===")

# Example conftest.py content:
"""
import pytest

@pytest.fixture
def shared_fixture():
    return {"shared": "data"}

@pytest.fixture(scope="session")
def database():
    # Setup database connection
    yield "db_connection"
    # Teardown database connection

"""

# 10. Pytest Plugins
print("\n=== PYTEST PLUGINS ===")

# Example plugin implementation
def pytest_addoption(parser):
    """Add command line option"""
    parser.addoption("--env", action="store", default="test",
                     help="Environment to run tests against")

def pytest_configure(config):
    """Configure tests"""
    env = config.getoption("--env")
    print(f"Running tests in {env} environment")

def pytest_collection_modifyitems(config, items):
    """Modify test collection"""
    for item in items:
        if "integration" in item.name:
            item.add_marker(pytest.mark.integration)

# 11. Pytest Performance Testing
print("\n=== PYTEST PERFORMANCE TESTING ===")

import time

def test_performance_benchmark():
    """Performance benchmark test"""
    def fast_operation():
        return sum(range(1000))

    start_time = time.time()
    result = fast_operation()
    end_time = time.time()

    assert result == 499500  # Sum of 0-999
    assert end_time - start_time < 0.01  # Should be fast

@pytest.mark.performance
def test_slow_operation():
    """Marked as performance test"""
    time.sleep(0.1)
    assert True

# 12. Pytest Skip and Skipif
print("\n=== PYTEST SKIP AND SKIPIF ===")

def test_skip_conditionally():
    """Test that can be skipped"""
    import sys
    if sys.version_info < (3, 6):
        pytest.skip("Requires Python 3.6+")
    assert True

def test_skip_always():
    """Test that is always skipped"""
    pytest.skip("This test is skipped")

@pytest.mark.skipif(
    condition=math.sqrt(16) != 4,
    reason="Math is broken"
)
def test_skipif():
    """Test that is conditionally skipped"""
    assert True

# 13. Pytest Xfail
print("\n=== PYTEST XFAIL ===")

def test_xfail():
    """Test expected to fail"""
    pytest.xfail("This test is expected to fail")
    assert False

# 14. Pytest Parametrize with CSV
print("\n=== PYTEST PARAMETRIZE WITH CSV ===")

import csv
from io import StringIO

@pytest.fixture
def csv_data():
    """CSV data fixture"""
    csv_content = """name,age,city
Alice,25,New York
Bob,30,Chicago
Charlie,35,Los Angeles"""
    return csv_content

def test_csv_parsing(csv_data):
    """Test CSV parsing"""
    f = StringIO(csv_data)
    reader = csv.reader(f)
    rows = list(reader)
    assert len(rows) == 4
    assert rows[1] == ["Alice", "25", "New York"]

# 15. Pytest with Async
print("\n=== PYTEST WITH ASYNC ===")

import asyncio

@pytest.mark.asyncio
async def test_async_function():
    """Test async function"""
    await asyncio.sleep(0.1)
    assert True

@pytest.mark.asyncio
async def test_async_operation():
    """Test async operation"""
    result = await asyncio.gather(
        asyncio.sleep(0.1),
        asyncio.sleep(0.1)
    )
    assert result is None

# Run: pytest pytest_examples.py -v

print("\n=== END OF PYTEST EXAMPLES ===")