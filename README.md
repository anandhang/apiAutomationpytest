# Scalable Pytest Automation Framework

A comprehensive, production-ready test automation framework for APIs, microservices, and AI pipelines with integrated CI/CD support.

## 🎯 Features

### Core Features
- **pytest-based framework** with advanced fixtures and configuration
- **Multiple test types**: API, Microservices, AI Pipeline testing
- **Scalable architecture** supporting parallel test execution
- **CI/CD integration** with GitHub Actions, Azure DevOps support
- **Comprehensive error handling** with custom exceptions
- **Retry logic and resilience patterns** built-in
- **Data generation** using Faker for realistic test data

### Testing Capabilities
- ✅ RESTful API testing with request/response validation
- ✅ Microservices communication and workflow testing
- ✅ AI/ML pipeline testing and inference validation
- ✅ Database testing (PostgreSQL, MySQL, MongoDB)
- ✅ Redis caching layer testing
- ✅ Performance and load testing support
- ✅ Coverage reporting with pytest-cov
- ✅ HTML and Allure report generation

### CI/CD Integration
- 🚀 GitHub Actions workflows
- 🐳 Docker and Docker Compose support
- 📊 Automated report generation
- 🔒 Security scanning (Bandit, Safety)
- 📈 Coverage tracking with Codecov integration
- 🔄 Parallel test execution

## 📋 Project Structure

```
apiAutomationpytest/
├── core/                    # Core framework modules
│   ├── api_client.py       # HTTP client with retry logic
│   ├── database.py         # Database connectors
│   └── exceptions.py       # Custom exceptions and logging
├── config/                  # Configuration management
│   └── settings.py         # Environment-based settings
├── utils/                   # Utility functions
│   └── helpers.py          # Data generators, validators, assertions
├── fixtures/               # Shared test fixtures
├── tests/                  # Test suites
│   ├── api/               # API endpoint tests
│   ├── microservices/     # Microservice tests
│   └── ai_pipeline/       # AI pipeline tests
├── .github/workflows/      # GitHub Actions CI/CD
├── conftest.py            # Pytest configuration and fixtures
├── pytest.ini             # Pytest settings
├── requirements.txt       # Python dependencies
├── Dockerfile             # Container image definition
├── docker-compose.yml     # Multi-container setup
└── README.md              # This file
```

## 🚀 Quick Start

### Prerequisites
- Python 3.9+
- pip or conda
- Docker (optional, for containerized testing)
- Git

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/yourusername/apiAutomationpytest.git
cd apiAutomationpytest
```

2. **Create virtual environment**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Configure environment**
```bash
cp .env.example .env
# Edit .env with your configuration
```

### Running Tests

#### Run all tests
```bash
pytest tests/ -v
```

#### Run specific test module
```bash
pytest tests/api/ -v
pytest tests/microservices/ -v
pytest tests/ai_pipeline/ -v
```

#### Run with markers
```bash
# Smoke tests only
pytest -m smoke -v

# API tests only
pytest -m api -v

# Integration tests
pytest -m integration -v

# Critical tests
pytest -m critical -v
```

#### Run with coverage
```bash
pytest tests/ --cov=core --cov=config --cov=utils --cov-report=html
```

#### Run with parallel execution
```bash
pytest tests/ -n auto  # Uses all CPU cores
```

#### Generate reports
```bash
# HTML report
pytest tests/ --html=report.html --self-contained-html

# Allure report
pytest tests/ --alluredir=allure-results
allure serve allure-results
```

## 📝 Configuration

### Environment Variables (.env)

```env
# API Configuration
API_BASE_URL=http://localhost:8000
API_TIMEOUT=10
API_RETRIES=3

# Database Configuration
DB_HOST=localhost
DB_PORT=5432
DB_USERNAME=postgres
DB_PASSWORD=password
DB_NAME=testdb
DB_TYPE=postgresql

# Redis Configuration
REDIS_HOST=localhost
REDIS_PORT=6379

# AI Pipeline Configuration
AI_PIPELINE_URL=http://localhost:8003
AI_API_KEY=your_api_key_here

# Test Configuration
TEST_ENVIRONMENT=local
ENABLE_ALLURE_REPORTS=true
LOG_LEVEL=INFO
```

## 🧪 Writing Tests

### API Testing Example

```python
import pytest
from core.api_client import APIClient

@pytest.mark.api
class TestUserAPI:
    def test_create_user(self, api_client: APIClient, data_generator):
        """Test creating a new user."""
        user_data = {
            "name": data_generator.name(),
            "email": data_generator.email(),
        }
        
        response = api_client.post("/users", json_data=user_data)
        
        assert response.get("id") is not None
        assert response.get("name") == user_data["name"]
```

### Microservices Testing Example

```python
@pytest.mark.microservices
class TestOrderService:
    def test_order_workflow(self, microservice_client_1, microservice_client_2):
        """Test order processing workflow."""
        # Create order
        order = microservice_client_1.post("/orders", json_data={...})
        
        # Process payment
        payment = microservice_client_2.post("/payments", json_data={...})
        
        assert order.get("status") == "pending"
        assert payment.get("status") == "completed"
```

### AI Pipeline Testing Example

```python
@pytest.mark.ai_pipeline
class TestAIPipeline:
    def test_text_classification(self, ai_pipeline_client):
        """Test AI model inference."""
        response = ai_pipeline_client.post(
            "/inference/classify",
            json_data={"text": "Test content"}
        )
        
        assert response.get("classification") is not None
        assert 0 <= response.get("confidence") <= 1
```

## 🐳 Docker Support

### Build and Run with Docker

```bash
# Build image
docker build -t api-automation:latest .

# Run tests in container
docker run --rm api-automation:latest

# Run with custom command
docker run --rm api-automation:latest pytest tests/api/ -v
```

### Docker Compose

```bash
# Start services and run tests
docker-compose up

# Run specific tests
docker-compose exec api-tests pytest tests/api/ -v

# Stop services
docker-compose down
```

## 🔄 CI/CD Integration

### GitHub Actions

Automated testing on every push and pull request:

```bash
# Workflows run automatically on:
# - Push to main/develop
# - Pull requests to main/develop
# - Daily schedule (2 AM UTC)
```

Workflow steps:
- ✅ Lint code (flake8)
- ✅ Run unit tests
- ✅ Run integration tests
- ✅ Generate coverage reports
- ✅ Security scanning
- ✅ Docker image build and push
- ✅ Allure report generation

### Local Testing Before Push

```bash
# Run all checks locally
make test-all

# Or manually:
flake8 . --max-line-length=127
pytest tests/ -v --cov
```

## 📊 Reports

### Coverage Report
```bash
pytest tests/ --cov=core --cov=config --cov=utils --cov-report=html
open htmlcov/index.html
```

### Allure Report
```bash
pytest tests/ --alluredir=allure-results
allure serve allure-results
```

### HTML Report
```bash
pytest tests/ --html=report.html --self-contained-html
```

## 🛠 Utilities and Helpers

### DataGenerator
```python
from utils.helpers import DataGenerator

gen = DataGenerator()
email = gen.email()
name = gen.name()
uuid = gen.uuid()
phone = gen.phone()
credit_card = gen.credit_card()
```

### AssertionHelper
```python
from utils.helpers import AssertionHelper

AssertionHelper.assert_equal(actual, expected)
AssertionHelper.assert_in(item, container)
AssertionHelper.assert_greater_than(value, min_value)
```

### APIClient
```python
from core.api_client import APIClient

client = APIClient("https://api.example.com", timeout=10)
client.set_auth_token("token_here")
response = client.get("/endpoint")
response = client.post("/endpoint", json_data={...})
response = client.put("/endpoint", json_data={...})
response = client.delete("/endpoint")
```

## 🔐 Security

### Security Scanning
```bash
# Bandit - security issue detection
bandit -r core utils config tests

# Safety - dependency vulnerability check
safety check
```

## 📚 Best Practices

1. **Test Organization**
   - Group related tests in classes
   - Use descriptive test names
   - One assertion per test when possible

2. **Fixtures**
   - Use fixtures for setup/teardown
   - Leverage scope (function, class, session)
   - Use parametrization for data-driven tests

3. **Error Handling**
   - Use custom exceptions
   - Log meaningful error messages
   - Include context in failures

4. **CI/CD**
   - Run tests locally before pushing
   - Keep tests independent
   - Use markers for test categorization

5. **Data Management**
   - Use fake data generators
   - Clean up test data
   - Isolate test environments

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Write tests for new features
4. Ensure all tests pass
5. Submit a pull request

## 📝 Test Markers

Available pytest markers:

```
@pytest.mark.api           # API endpoint tests
@pytest.mark.microservices # Microservice tests
@pytest.mark.ai_pipeline   # AI pipeline tests
@pytest.mark.smoke         # Quick smoke tests
@pytest.mark.integration   # Integration tests
@pytest.mark.unit          # Unit tests
@pytest.mark.regression    # Regression tests
@pytest.mark.critical      # Critical functionality
@pytest.mark.slow          # Long-running tests
```

## 🐛 Debugging

### Enable Debug Logging
```bash
pytest tests/ -v --log-cli-level=DEBUG
```

### Run Single Test with Debugging
```bash
pytest tests/api/test_example_api.py::TestUserAPI::test_create_user -vv -s
```

### Use pytest breakpoint
```python
def test_something():
    x = 5
    breakpoint()  # Debugger will pause here
    assert x == 5
```

## 📞 Support

For issues, questions, or contributions, please open an issue on GitHub.

## 📄 License

This project is licensed under the MIT License - see LICENSE file for details.

## 📖 Additional Resources

- [pytest Documentation](https://docs.pytest.org/)
- [Requests Library](https://docs.python-requests.org/)
- [Pydantic Settings](https://docs.pydantic.dev/latest/concepts/settings/)
- [SQLAlchemy ORM](https://docs.sqlalchemy.org/)
- [Docker Documentation](https://docs.docker.com/)
- [GitHub Actions](https://docs.github.com/en/actions)

---

**Built with ❤️ for scalable test automation**
