"""Utilities module with helper functions."""

from typing import Any, Dict, List, Optional
import uuid
import random
import string
from datetime import datetime, timedelta
from faker import Faker
import json


class DataGenerator:
    """Generate fake test data."""
    
    def __init__(self):
        self.faker = Faker()
    
    def email(self) -> str:
        """Generate random email."""
        return self.faker.email()
    
    def name(self) -> str:
        """Generate random name."""
        return self.faker.name()
    
    def phone(self) -> str:
        """Generate random phone number."""
        return self.faker.phone_number()
    
    def address(self) -> str:
        """Generate random address."""
        return self.faker.address()
    
    def uuid(self) -> str:
        """Generate UUID."""
        return str(uuid.uuid4())
    
    def random_string(self, length: int = 10) -> str:
        """Generate random string."""
        return ''.join(random.choices(string.ascii_letters + string.digits, k=length))
    
    def random_number(self, min_val: int = 0, max_val: int = 1000) -> int:
        """Generate random number."""
        return random.randint(min_val, max_val)
    
    def credit_card(self) -> str:
        """Generate fake credit card number."""
        return self.faker.credit_card_number()
    
    def future_date(self, days: int = 30) -> str:
        """Generate future date."""
        date = datetime.now() + timedelta(days=days)
        return date.strftime("%Y-%m-%d")


class ResponseValidator:
    """Validate API responses."""
    
    @staticmethod
    def validate_status_code(response: Dict, expected_code: int) -> bool:
        """Validate status code."""
        status = response.get("status") or response.get("status_code")
        return status == expected_code
    
    @staticmethod
    def validate_keys_exist(response: Dict, required_keys: List[str]) -> bool:
        """Validate required keys exist in response."""
        return all(key in response for key in required_keys)
    
    @staticmethod
    def validate_type(value: Any, expected_type: type) -> bool:
        """Validate value type."""
        return isinstance(value, expected_type)
    
    @staticmethod
    def validate_not_null(value: Any) -> bool:
        """Validate value is not None."""
        return value is not None
    
    @staticmethod
    def validate_value_in_list(value: Any, allowed_values: List) -> bool:
        """Validate value is in allowed list."""
        return value in allowed_values
    
    @staticmethod
    def validate_response_time(response_time: float, max_time: float) -> bool:
        """Validate response time is within limit."""
        return response_time <= max_time


class AssertionHelper:
    """Helper for common assertions."""
    
    @staticmethod
    def assert_equal(actual: Any, expected: Any, msg: str = "") -> None:
        """Assert values are equal."""
        assert actual == expected, f"{msg}: Expected {expected}, got {actual}"
    
    @staticmethod
    def assert_not_equal(actual: Any, expected: Any, msg: str = "") -> None:
        """Assert values are not equal."""
        assert actual != expected, f"{msg}: Expected not {expected}, got {actual}"
    
    @staticmethod
    def assert_in(item: Any, container: Any, msg: str = "") -> None:
        """Assert item is in container."""
        assert item in container, f"{msg}: {item} not in {container}"
    
    @staticmethod
    def assert_not_in(item: Any, container: Any, msg: str = "") -> None:
        """Assert item is not in container."""
        assert item not in container, f"{msg}: {item} in {container}"
    
    @staticmethod
    def assert_greater_than(actual: Any, expected: Any, msg: str = "") -> None:
        """Assert actual is greater than expected."""
        assert actual > expected, f"{msg}: {actual} is not greater than {expected}"
    
    @staticmethod
    def assert_less_than(actual: Any, expected: Any, msg: str = "") -> None:
        """Assert actual is less than expected."""
        assert actual < expected, f"{msg}: {actual} is not less than {expected}"
    
    @staticmethod
    def assert_true(condition: bool, msg: str = "") -> None:
        """Assert condition is true."""
        assert condition, msg or "Condition is not true"
    
    @staticmethod
    def assert_false(condition: bool, msg: str = "") -> None:
        """Assert condition is false."""
        assert not condition, msg or "Condition is not false"


def pretty_print_json(data: Dict) -> str:
    """Pretty print JSON data."""
    return json.dumps(data, indent=2)
