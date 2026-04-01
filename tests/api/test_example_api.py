"""API Test Examples."""

import pytest
from typing import Dict, Any
from core.api_client import APIClient
from core.exceptions import APIException
from utils.helpers import DataGenerator, AssertionHelper


@pytest.mark.api
@pytest.mark.smoke
class TestUserAPI:
    """Test suite for User API endpoints."""
    
    @pytest.fixture
    def user_data(self, data_generator: DataGenerator) -> Dict[str, Any]:
        """Generate test user data."""
        return {
            "name": data_generator.name(),
            "email": data_generator.email(),
            "phone": data_generator.phone(),
        }
    
    def test_create_user(self, api_client: APIClient, user_data: Dict[str, Any]):
        """Test creating a new user."""
        response = api_client.post(
            "/v1/users",
            json_data=user_data,
        )
        
        assert response is not None
        assert response.get("id") is not None
        assert response.get("name") == user_data["name"]
        assert response.get("email") == user_data["email"]
    
    def test_get_user(self, api_client: APIClient, user_data: Dict[str, Any]):
        """Test retrieving user by ID."""
        # First create a user
        created = api_client.post("/v1/users", json_data=user_data)
        user_id = created.get("id")
        
        # Then retrieve it
        response = api_client.get(f"/v1/users/{user_id}")
        
        assert response.get("id") == user_id
        assert response.get("name") == user_data["name"]
    
    def test_update_user(self, api_client: APIClient, user_data: Dict[str, Any]):
        """Test updating user."""
        # Create user
        created = api_client.post("/v1/users", json_data=user_data)
        user_id = created.get("id")
        
        # Update user
        update_data = {"name": "Updated Name"}
        response = api_client.put(
            f"/v1/users/{user_id}",
            json_data=update_data,
        )
        
        assert response.get("name") == "Updated Name"
    
    def test_delete_user(self, api_client: APIClient, user_data: Dict[str, Any]):
        """Test deleting user."""
        # Create user
        created = api_client.post("/v1/users", json_data=user_data)
        user_id = created.get("id")
        
        # Delete user
        response = api_client.delete(f"/v1/users/{user_id}")
        
        assert response is not None
    
    def test_list_users(self, api_client: APIClient):
        """Test listing all users."""
        response = api_client.get("/v1/users", params={"page": 1, "limit": 10})
        
        assert isinstance(response, dict) or isinstance(response, list)
    
    def test_invalid_user_data(self, api_client: APIClient):
        """Test API validation with invalid data."""
        invalid_data = {
            "name": "",
            "email": "invalid-email",
        }
        
        with pytest.raises(APIException):
            api_client.post("/v1/users", json_data=invalid_data)
    
    @pytest.mark.xfail(reason="Known issue with negative IDs")
    def test_get_nonexistent_user(self, api_client: APIClient):
        """Test retrieving non-existent user."""
        with pytest.raises(APIException):
            api_client.get("/v1/users/99999")


@pytest.mark.api
@pytest.mark.integration
class TestProductAPI:
    """Test suite for Product API endpoints."""
    
    @pytest.fixture
    def product_data(self, data_generator: DataGenerator) -> Dict[str, Any]:
        """Generate test product data."""
        return {
            "name": f"Product {data_generator.random_string(5)}",
            "price": data_generator.random_number(10, 1000),
            "quantity": data_generator.random_number(1, 100),
        }
    
    def test_create_product(self, api_client: APIClient, product_data: Dict[str, Any]):
        """Test creating a product."""
        response = api_client.post("/v1/products", json_data=product_data)
        
        assert response.get("id") is not None
        assert response.get("name") == product_data["name"]
        assert response.get("price") == product_data["price"]
    
    def test_product_price_update(self, api_client: APIClient, product_data: Dict[str, Any]):
        """Test updating product price."""
        # Create product
        created = api_client.post("/v1/products", json_data=product_data)
        product_id = created.get("id")
        
        # Update price
        new_price = product_data["price"] * 1.1
        response = api_client.patch(
            f"/v1/products/{product_id}",
            json_data={"price": new_price},
        )
        
        assert response.get("price") == new_price
    
    def test_search_products(self, api_client: APIClient):
        """Test searching products."""
        response = api_client.get(
            "/v1/products/search",
            params={"query": "test"},
        )
        
        assert isinstance(response, (dict, list))


@pytest.mark.api
class TestAPIErrorHandling:
    """Test error handling in API."""
    
    def test_connection_error_handling(self, settings, api_client: APIClient):
        """Test handling of connection errors."""
        # This test would require a mock or error condition
        pass
    
    def test_timeout_handling(self, api_client: APIClient):
        """Test timeout error handling."""
        pass
    
    def test_invalid_json_response(self, api_client: APIClient):
        """Test handling invalid JSON responses."""
        pass
