# Contributing Guide

## Getting Started

1. **Fork the repository**
   ```bash
   git clone https://github.com/yourusername/apiAutomationpytest.git
   cd apiAutomationpytest
   ```

2. **Set up development environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # Windows: venv\Scripts\activate
   pip install -r requirements.txt
   pip install pytest-xdist black flake8 isort
   ```

3. **Create a feature branch**
   ```bash
   git checkout -b feature/your-feature-name
   ```

## Code Standards

### Style Guide
- Follow PEP 8
- Use 4 spaces for indentation
- Maximum line length: 127 characters
- Use type hints where possible

### Code Quality

**Format your code**
```bash
black core config utils tests
isort core config utils tests
```

**Lint your code**
```bash
flake8 . --max-line-length=127
```

### Commit Messages
- Use clear, descriptive messages
- Reference issues: "Fix #123"
- Use imperative mood: "Add feature" not "Added feature"

Example:
```
Add user creation API tests

- Add test for creating users with valid data
- Add test for validation errors
- Add test for duplicate email handling

Fixes #123
```

## Testing Requirements

### Before Submitting PR

1. **Run all tests locally**
   ```bash
   pytest tests/ -v
   ```

2. **Check coverage**
   ```bash
   pytest tests/ --cov=core --cov=config --cov=utils --cov-report=term-missing
   ```

3. **Run linting**
   ```bash
   flake8 .
   ```

### Test Guidelines

- Write tests for new features
- Maintain or increase code coverage
- Use descriptive test names
- Group related tests in classes
- Use fixtures for common setup

Example test:
```python
@pytest.mark.api
class TestUserCreation:
    """Test suite for user creation."""
    
    def test_create_user_success(self, api_client, data_generator):
        """Test successful user creation."""
        user_data = {
            "name": data_generator.name(),
            "email": data_generator.email(),
        }
        
        response = api_client.post("/users", json_data=user_data)
        
        assert response.get("id") is not None
        assert response.get("email") == user_data["email"]
    
    def test_create_user_duplicate_email(self, api_client):
        """Test creating user with duplicate email."""
        with pytest.raises(APIException):
            api_client.post("/users", json_data={
                "name": "Test",
                "email": "duplicate@example.com",
            })
```

## Documentation

### README Updates
- Document new features in README.md
- Add usage examples
- Update project structure if changed

### Code Documentation
- Add docstrings to functions/classes
- Use Google-style docstrings
- Document parameters and return values

Example:
```python
def process_data(input_path: str, output_path: str) -> Dict[str, Any]:
    """Process data from input file to output file.
    
    Args:
        input_path: Path to input file
        output_path: Path to output file
    
    Returns:
        Dictionary with processing results
    
    Raises:
        FileNotFoundError: If input file doesn't exist
    """
    pass
```

## Pull Request Process

1. **Update documentation**
   - README.md if needed
   - TECHNICAL_DOCS.md if new features
   - Code comments for complex logic

2. **Create detailed PR description**
   ```markdown
   ## Description
   Brief description of changes
   
   ## Type of Change
   - [ ] Bug fix
   - [ ] New feature
   - [ ] Enhancement
   
   ## Checklist
   - [ ] Tests added/updated
   - [ ] Documentation updated
   - [ ] No breaking changes
   - [ ] Code follows style guide
   - [ ] All tests pass
   
   ## Related Issues
   Closes #123
   ```

3. **Wait for review**
   - Address feedback
   - Update code as needed
   - Rebase if needed

## Issue Reporting

### Bug Report
```markdown
## Description
Clear description of the bug

## Steps to Reproduce
1. Step 1
2. Step 2
3. Step 3

## Expected Behavior
What should happen

## Actual Behavior
What actually happens

## Environment
- Python: 3.x
- OS: Windows/Mac/Linux
- pytest version: x.x
```

### Feature Request
```markdown
## Description
Clear description of feature

## Use Case
Why this feature is needed

## Proposed Solution
How it could be implemented

## Alternatives
Other approaches considered
```

## Development Workflow

### Local Testing
```bash
# Run specific test file
pytest tests/api/test_example_api.py -v

# Run specific test class
pytest tests/api/test_example_api.py::TestUserAPI -v

# Run specific test method
pytest tests/api/test_example_api.py::TestUserAPI::test_create_user -v

# Run with markers
pytest -m smoke -v
pytest -m api | integration -v
```

### Debugging
```bash
# Print statements
pytest tests/ -s

# Verbose output
pytest tests/ -v -v

# Debug mode
pytest tests/ --pdb

# Show local variables
pytest tests/ --pdb --pdbcls=IPython.terminal.debugger:Pdb
```

## Code Review Checklist

**For Maintainers**

- [ ] Code follows style guide
- [ ] Tests are comprehensive
- [ ] Documentation is clear
- [ ] No obvious bugs or issues
- [ ] Performance impact is acceptable
- [ ] Security considerations addressed
- [ ] Breaking changes documented
- [ ] Changelog updated

## Release Process

1. Update version in setup.py or pyproject.toml
2. Update CHANGELOG.md
3. Create git tag: `git tag v1.0.0`
4. Push tag: `git push origin v1.0.0`
5. Create GitHub release

## Questions?

- Check existing issues and PRs
- Review documentation
- Ask in discussions section
- Join our communication channels

Thank you for contributing! 🎉
