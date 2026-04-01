# Quick Start Guide

## Installation & Setup (5 minutes)

### 1. Prerequisites
- Python 3.9+
- pip
- Git

### 2. Installation Steps

**Clone and setup:**
```bash
git clone https://github.com/yourusername/apiAutomationpytest.git
cd apiAutomationpytest

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Configure environment
cp .env.example .env
# Edit .env with your API endpoints and credentials
```

## Running Tests (3 commands)

### Run All Tests
```bash
pytest tests/ -v
```

### Run Specific Test Suite
```bash
# API tests only
pytest tests/api/ -v

# Microservices tests
pytest tests/microservices/ -v

# AI Pipeline tests
pytest tests/ai_pipeline/ -v
```

### Generate Report
```bash
pytest tests/ --html=report.html --self-contained-html
open report.html
```

## Using Makefile Commands

**See all commands:**
```bash
make help
```

**Common commands:**
```bash
make test          # Run all tests
make lint          # Check code style
make coverage      # Generate coverage report
make docker-up     # Start Docker services
make clean         # Clean cache files
```

## Writing Your First Test

### Create a new test file
Create `tests/api/test_my_api.py`:

```python
import pytest
from core.api_client import APIClient

@pytest.mark.api
class TestMyAPI:
    def test_get_endpoint(self, api_client: APIClient):
        """Test GET endpoint."""
        response = api_client.get("/my-endpoint")
        assert response is not None
    
    def test_post_endpoint(self, api_client: APIClient, data_generator):
        """Test POST endpoint."""
        data = {
            "name": data_generator.name(),
            "email": data_generator.email(),
        }
        response = api_client.post("/my-endpoint", json_data=data)
        assert response.get("id") is not None
```

### Run your test
```bash
pytest tests/api/test_my_api.py -v
```

## Project Structure Overview

```
apiAutomationpytest/
├── core/                          # Framework core
│   ├── api_client.py             # HTTP client with retries
│   ├── database.py               # Database connectors
│   └── exceptions.py             # Custom exceptions
├── config/settings.py             # Configuration
├── utils/helpers.py               # Data generators, assertions
├── fixtures/advanced_fixtures.py # Advanced test fixtures
├── tests/                         # Test suites
│   ├── api/                      # API tests
│   ├── microservices/            # Microservice tests
│   └── ai_pipeline/              # AI Pipeline tests
├── .github/workflows/             # GitHub Actions CI/CD
├── conftest.py                   # Pytest configuration
├── requirements.txt              # Dependencies
├── Dockerfile                    # Container image
├── docker-compose.yml            # Local environment
├── Makefile                      # Automation commands
└── README.md                     # Documentation
```

## Key Files to Edit

### `.env` - Configuration
```env
API_BASE_URL=http://your-api:8000
DB_HOST=localhost
REDIS_HOST=localhost
```

### `tests/api/test_your_api.py` - Your Tests
```python
@pytest.mark.api
def test_your_endpoint(api_client):
    response = api_client.get("/endpoint")
    assert response.get("id") is not None
```

### `conftest.py` - Global Fixtures
Add fixtures used across all tests here.

## FAQ

**Q: How do I run tests in parallel?**
```bash
pytest tests/ -n auto
```

**Q: How do I debug a failing test?**
```bash
pytest tests/api/test_file.py::TestClass::test_method -vv -s
```

**Q: How do I generate an Allure report?**
```bash
pytest tests/ --alluredir=allure-results
allure serve allure-results
```

**Q: How do I run tests in Docker?**
```bash
docker-compose up
```

**Q: How do I add a new marker?**
Add to `pytest.ini`:
```ini
[pytest]
markers =
    mymarker: My custom marker
```

## Next Steps

1. **Configure your API endpoints** in `.env`
2. **Write your first test** in `tests/api/`
3. **Run tests locally** with `pytest tests/ -v`
4. **Set up CI/CD** using GitHub Actions or Azure DevOps
5. **Deploy** using Docker or Container Apps

## Resources

- [Framework Documentation](README.md)
- [Technical Details](TECHNICAL_DOCS.md)
- [Contributing Guide](CONTRIBUTING.md)
- [pytest Documentation](https://docs.pytest.org/)

## Support

- 📚 Check the [README.md](README.md) for comprehensive documentation
- 🔧 See [TECHNICAL_DOCS.md](TECHNICAL_DOCS.md) for advanced features
- 🤝 Review [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines
- 🐛 [Create an issue](https://github.com/yourusername/apiAutomationpytest/issues) for bugs

---

**You're all set! Start writing tests! 🚀**
