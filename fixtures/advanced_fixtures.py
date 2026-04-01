"""Advanced fixtures for parametrized and complex testing scenarios."""

import pytest
from typing import List, Dict, Any
from core.api_client import APIClient
from utils.helpers import DataGenerator


class TestDataFactory:
    """Factory for generating test data."""
    
    @staticmethod
    def create_user(name=None, email=None, phone=None):
        """Create user test data."""
        return {
            "name": name or DataGenerator().name(),
            "email": email or DataGenerator().email(),
            "phone": phone or DataGenerator().phone(),
        }
    
    @staticmethod
    def create_product(name=None, price=None):
        """Create product test data."""
        return {
            "name": name or f"Product {DataGenerator().random_string(5)}",
            "price": price or DataGenerator().random_number(10, 1000),
            "quantity": DataGenerator().random_number(1, 100),
        }
    
    @staticmethod
    def create_order(items=None, total=None):
        """Create order test data."""
        return {
            "items": items or [{"product_id": "prod_1", "quantity": 1}],
            "total_amount": total or 100.00,
        }


@pytest.fixture
def test_data_factory():
    """Provide test data factory."""
    return TestDataFactory()


@pytest.fixture(params=[
    {"name": "John Doe", "email": "john@example.com"},
    {"name": "Jane Smith", "email": "jane@example.com"},
    {"name": "Bob Johnson", "email": "bob@example.com"},
])
def parametrized_user_data(request):
    """Parametrized user data for multiple test runs."""
    return request.param


@pytest.fixture(params=[10, 50, 100, 500])
def page_limit(request):
    """Parametrized pagination limits."""
    return request.param


@pytest.fixture
def api_response_validator():
    """Validate API responses."""
    class ResponseValidator:
        @staticmethod
        def validate_schema(response: Dict, required_fields: List[str]):
            """Validate response has required fields."""
            for field in required_fields:
                assert field in response, f"Missing required field: {field}"
        
        @staticmethod
        def validate_types(response: Dict, type_mapping: Dict[str, type]):
            """Validate field types."""
            for field, expected_type in type_mapping.items():
                assert field in response, f"Missing field: {field}"
                assert isinstance(response[field], expected_type), \
                    f"Field {field} should be {expected_type}, got {type(response[field])}"
    
    return ResponseValidator()


@pytest.fixture
def mock_api_responses():
    """Provide mock API responses for testing."""
    return {
        "user_created": {
            "id": "user_123",
            "name": "Test User",
            "email": "test@example.com",
            "created_at": "2024-01-01T00:00:00Z",
        },
        "product_list": {
            "items": [
                {"id": "prod_1", "name": "Product 1", "price": 100},
                {"id": "prod_2", "name": "Product 2", "price": 200},
            ],
            "total": 2,
        },
        "error_400": {
            "error": "Bad Request",
            "message": "Invalid input parameters",
            "status": 400,
        },
    }
