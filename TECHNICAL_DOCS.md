# Technical Documentation

## Framework Architecture

### Core Components

#### 1. API Client (`core/api_client.py`)
- Robust HTTP client with automatic retry logic
- Built-in timeout and error handling
- Request/response logging
- Support for multiple HTTP methods (GET, POST, PUT, PATCH, DELETE)
- Authentication token management

**Key Features:**
- Exponential backoff retry strategy
- Comprehensive error handling with custom exceptions
- Request history tracking
- Session management

#### 2. Configuration Management (`config/settings.py`)
- Pydantic-based settings management
- Environment variable loading from .env
- Support for multiple database types
- Connection string generation

**Supported Databases:**
- PostgreSQL
- MySQL  
- MongoDB

#### 3. Database Connectors (`core/database.py`)
- SQLAlchemy-based SQL database support
- PyMongo-based MongoDB support
- Raw SQL query execution
- Table inspection and manipulation

#### 4. Utilities and Helpers (`utils/helpers.py`)
- DataGenerator: Faker-based test data generation
- ResponseValidator: API response validation
- AssertionHelper: Common assertion patterns

### Test Organization

```
tests/
├── api/                 # RESTful API testing
│   └── test_example_api.py
├── microservices/       # Inter-service communication
│   └── test_example_microservices.py
└── ai_pipeline/         # ML/AI pipeline testing
    └── test_example_ai_pipeline.py
```

## Creating Custom Tests

### 1. API Tests

```python
import pytest
from core.api_client import APIClient
from utils.helpers import DataGenerator

@pytest.mark.api
class TestMyAPI:
    def test_endpoint(self, api_client: APIClient, data_generator: DataGenerator):
        # Prepare test data
        payload = {"name": data_generator.name()}
        
        # Make request
        response = api_client.post("/endpoint", json_data=payload)
        
        # Verify response
        assert response.get("id") is not None
```

### 2. Microservices Tests

```python
@pytest.mark.microservices
@pytest.mark.integration
def test_service_integration(microservice_client_1, microservice_client_2):
    # Call first service
    result1 = microservice_client_1.get("/data")
    
    # Use result in second service
    response = microservice_client_2.post("/process", json_data=result1)
    
    assert response.get("status") == "processed"
```

### 3. Database Tests

```python
def test_database_operation(db_connector):
    # Get data
    data = db_connector.get_table_data("users", limit=10)
    
    # Assert
    assert len(data) > 0
    assert "id" in data[0]
```

### 4. Parametrized Tests

```python
@pytest.mark.parametrize("email,valid", [
    ("valid@email.com", True),
    ("invalid.email", False),
    ("test@domain.co.uk", True),
])
def test_email_validation(email, valid):
    result = validate_email(email)
    assert result == valid
```

## Running Tests with Different Configurations

### By Marker
```bash
pytest -m api         # Only API tests
pytest -m smoke       # Only smoke tests
pytest -m critical    # Only critical tests
```

### By Module
```bash
pytest tests/api/test_example_api.py::TestUserAPI::test_create_user
```

### With Options
```bash
pytest --timeout=30           # Set timeout
pytest -n auto               # Parallel execution
pytest --maxfail=3           # Stop after 3 failures
pytest -k "test_create"      # Tests matching pattern
```

## Debugging

### Print Debug Information
```python
def test_something(api_client):
    response = api_client.get("/endpoint")
    print(f"Response: {response}")  # Shows in output with -s flag
    assert response is not None
```

### Use Debugger
```python
def test_something():
    x = 5
    breakpoint()  # Execution pauses here
    assert x == 5
```

### Verbose Logging
```bash
pytest tests/ -v --log-cli-level=DEBUG --log-cli=true
```

## Performance Testing

### Using pytest-benchmark
```python
def test_api_performance(benchmark):
    result = benchmark(some_function, arg1, arg2)
    assert result is not None
```

### Timeout Configuration
```python
@pytest.mark.timeout(10)  # 10 second timeout
def test_endpoint(api_client):
    response = api_client.get("/slow-endpoint")
```

## Mocking and Stubbing

### Using unittest.mock
```python
from unittest.mock import Mock, patch

def test_with_mock():
    mock_client = Mock()
    mock_client.get.return_value = {"id": 1}
    
    result = mock_client.get("/endpoint")
    assert result["id"] == 1
```

## CI/CD Integration

### GitHub Actions Workflow

The framework includes comprehensive GitHub Actions workflow that:
1. Runs tests on multiple Python versions
2. Executes linting checks
3. Generates coverage reports
4. Runs security scans
5. Builds Docker images

### Docker Execution

```bash
# Build image
docker build -t api-tests:latest .

# Run tests
docker run api-tests:latest pytest tests/

# Using Docker Compose
docker-compose up
docker-compose exec api-tests pytest tests/
```

## Best Practices

### 1. Test Naming
- Use descriptive names: `test_create_user_with_valid_data`
- Include action: `test_should_return_error`
- Avoid ambiguity

### 2. Fixture Scope
- `function`: Default, for each test
- `class`: For all tests in a class
- `module`: For all tests in a module
- `session`: For entire test session

### 3. Test Organization
```python
@pytest.mark.api
@pytest.mark.smoke
class TestUserAPI:
    @classmethod
    def setup_class(cls):
        """Class-level setup"""
        pass
    
    def setup_method(self):
        """Test-level setup"""
        pass
    
    def test_something(self):
        """Test implementation"""
        pass
    
    def teardown_method(self):
        """Test-level cleanup"""
        pass
```

### 4. Error Handling
```python
from core.exceptions import APIException

def test_error_handling(api_client):
    with pytest.raises(APIException) as exc_info:
        api_client.get("/nonexistent")
    
    assert "404" in str(exc_info.value)
```

### 5. Data Management
- Use DataGenerator for fake data
- Clean up test data after tests
- Use fixtures for shared test data
- Isolate tests from each other

## Extending the Framework

### Adding New Test Type

1. Create directory under `tests/`
2. Add `__init__.py` file
3. Create test files with `test_*.py` naming
4. Add marker to `pytest.ini`

### Adding New Fixture

```python
# In conftest.py or fixtures/advanced_fixtures.py

@pytest.fixture
def my_fixture():
    """My custom fixture."""
    setup()
    yield resource
    teardown()
```

### Adding New Utility

```python
# In utils/helpers.py

class MyUtility:
    @staticmethod
    def my_method():
        pass
```

## Troubleshooting

### Tests Not Running
- Check pytest discovery: `pytest --collect-only`
- Verify file naming: `test_*.py` or `*_test.py`
- Check class names: `Test*`

### Import Errors
- Ensure `__init__.py` exists in directories
- Check `PYTHONPATH`
- Verify module imports

### Fixture Issues
- Check fixture scope
- Verify fixture names in test parameters
- Use `pytest --fixtures` to list available

### Database Connection Issues
- Verify .env variables
- Check database service is running
- Test connection manually

---

**For more information, see the main README.md**
