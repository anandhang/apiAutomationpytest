.PHONY: help setup install install-dev lint format test test-api test-microservices test-ai coverage report clean docker-build docker-up docker-down

help:
	@echo "API Automation Framework - Available Commands"
	@echo ""
	@echo "Setup:"
	@echo "  make setup              - Create virtual environment and install dependencies"
	@echo "  make install            - Install dependencies"
	@echo "  make install-dev        - Install development dependencies"
	@echo ""
	@echo "Testing:"
	@echo "  make test               - Run all tests"
	@echo "  make test-api           - Run API tests"
	@echo "  make test-microservices - Run microservices tests"
	@echo "  make test-ai            - Run AI pipeline tests"
	@echo "  make test-smoke         - Run smoke tests only"
	@echo ""
	@echo "Code Quality:"
	@echo "  make lint               - Run linting (flake8)"
	@echo "  make format             - Format code (autopep8)"
	@echo "  make coverage           - Run tests with coverage"
	@echo "  make report             - Generate HTML coverage report"
	@echo ""
	@echo "Docker:"
	@echo "  make docker-build       - Build Docker image"
	@echo "  make docker-up          - Start Docker Compose services"
	@echo "  make docker-down        - Stop Docker Compose services"
	@echo "  make docker-test        - Run tests in Docker"
	@echo ""
	@echo "Cleanup:"
	@echo "  make clean              - Remove cache and temporary files"

setup:
	python -m venv venv
	. venv/bin/activate && pip install --upgrade pip && pip install -r requirements.txt
	cp .env.example .env
	@echo "Virtual environment created. Activate with: source venv/bin/activate"

install:
	pip install -r requirements.txt

install-dev:
	pip install -r requirements.txt
	pip install pytest-xdist pytest-benchmark flake8 black isort

lint:
	flake8 core config utils tests --max-line-length=127 --count --statistics

format:
	black core config utils tests

test:
	pytest tests/ -v --tb=short

test-api:
	pytest tests/api/ -v -m api

test-microservices:
	pytest tests/microservices/ -v -m microservices

test-ai:
	pytest tests/ai_pipeline/ -v -m ai_pipeline

test-smoke:
	pytest tests/ -v -m smoke

test-integration:
	pytest tests/ -v -m integration

test-unit:
	pytest tests/ -v -m unit

test-all: lint test coverage
	@echo "All checks passed!"

coverage:
	pytest tests/ --cov=core --cov=config --cov=utils --cov-report=html --cov-report=term-missing

report:
	@echo "Opening coverage report..."
	@python -m webbrowser htmlcov/index.html

allure:
	pytest tests/ --alluredir=allure-results
	allure serve allure-results

docker-build:
	docker build -t api-automation:latest .

docker-up:
	docker-compose up -d
	@echo "Services started. Run 'make docker-test' to execute tests."

docker-down:
	docker-compose down

docker-test:
	docker-compose exec -T api-tests pytest tests/ -v

docker-logs:
	docker-compose logs -f api-tests

clean:
	rm -rf __pycache__ .pytest_cache .coverage htmlcov .tox
	find . -type d -name "__pycache__" -exec rm -r {} + 2>/dev/null || true
	find . -type f -name "*.pyc" -delete
	rm -rf *.egg-info dist build
	@echo "Cleaned up temporary files"

security:
	bandit -r core utils config tests
	safety check

security-report:
	bandit -r core utils config tests -f json -o bandit-report.json
	safety check --json > safety-report.json
	@echo "Security reports generated: bandit-report.json, safety-report.json"
