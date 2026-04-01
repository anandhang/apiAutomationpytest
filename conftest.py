"""Pytest configuration and shared fixtures."""

import pytest
from typing import Generator, Dict, Any
import os
from dotenv import load_dotenv
from loguru import logger
import json

# Load environment variables
load_dotenv()

# Import core modules
from config.settings import get_settings
from core.api_client import APIClient
from core.database import DatabaseConnector, get_db_connector
from core.exceptions import setup_logger
from utils.helpers import DataGenerator, AssertionHelper


# Setup logging
test_logger = setup_logger("test_execution", get_settings().log_level)


@pytest.fixture(scope="session")
def settings():
    """Provide settings for entire test session."""
    return get_settings()


@pytest.fixture(scope="session")
def logger_fixture():
    """Provide logger for tests."""
    return test_logger


@pytest.fixture(scope="session")
def api_client(settings) -> APIClient:
    """Provide API client for API tests."""
    client = APIClient(
        base_url=settings.api_base_url,
        timeout=settings.api_timeout,
        max_retries=settings.api_retries,
    )
    logger.info(f"API Client initialized: {settings.api_base_url}")
    yield client
    client.session.close()


@pytest.fixture(scope="session")
def microservice_client_1(settings) -> APIClient:
    """Provide API client for first microservice."""
    client = APIClient(
        base_url=settings.microservice_1_url,
        timeout=settings.microservice_timeout,
        max_retries=settings.api_retries,
    )
    logger.info(f"Microservice 1 Client initialized: {settings.microservice_1_url}")
    yield client
    client.session.close()


@pytest.fixture(scope="session")
def microservice_client_2(settings) -> APIClient:
    """Provide API client for second microservice."""
    client = APIClient(
        base_url=settings.microservice_2_url,
        timeout=settings.microservice_timeout,
        max_retries=settings.api_retries,
    )
    logger.info(f"Microservice 2 Client initialized: {settings.microservice_2_url}")
    yield client
    client.session.close()


@pytest.fixture(scope="session")
def ai_pipeline_client(settings) -> APIClient:
    """Provide API client for AI pipeline."""
    headers = {"Authorization": f"Bearer {settings.ai_api_key}"}
    client = APIClient(
        base_url=settings.ai_pipeline_url,
        timeout=settings.api_timeout,
        max_retries=settings.api_retries,
        headers=headers,
    )
    logger.info(f"AI Pipeline Client initialized: {settings.ai_pipeline_url}")
    yield client
    client.session.close()


@pytest.fixture(scope="session")
def db_connector(settings):
    """Provide database connector."""
    connector = get_db_connector()
    logger.info(f"Database connector initialized: {settings.db_type}")
    yield connector
    connector.close()


@pytest.fixture
def data_generator() -> DataGenerator:
    """Provide data generator for test data."""
    return DataGenerator()


@pytest.fixture
def assertion_helper() -> AssertionHelper:
    """Provide assertion helper."""
    return AssertionHelper()


@pytest.fixture(autouse=True)
def test_logger_fixture(request):
    """Log test execution details."""
    logger.info(f"Starting test: {request.node.name}")
    yield
    logger.info(f"Completed test: {request.node.name}")


@pytest.fixture
def sample_user_data(data_generator) -> Dict[str, Any]:
    """Provide sample user data for tests."""
    return {
        "name": data_generator.name(),
        "email": data_generator.email(),
        "phone": data_generator.phone(),
        "address": data_generator.address(),
    }


@pytest.fixture
def sample_product_data(data_generator) -> Dict[str, Any]:
    """Provide sample product data for tests."""
    return {
        "name": f"Product {data_generator.random_string(5)}",
        "price": data_generator.random_number(10, 1000),
        "quantity": data_generator.random_number(1, 100),
        "description": data_generator.faker.text(),
    }


@pytest.fixture
def sample_api_request_headers() -> Dict[str, str]:
    """Provide common API headers."""
    return {
        "Content-Type": "application/json",
        "Accept": "application/json",
    }


# Pytest hooks

def pytest_configure(config):
    """Pytest configuration hook."""
    # Create necessary directories
    os.makedirs("logs", exist_ok=True)
    os.makedirs("screenshots", exist_ok=True)
    os.makedirs("test_data", exist_ok=True)
    os.makedirs("allure-results", exist_ok=True)
    
    logger.info("Test framework initialized")


def pytest_collection_modifyitems(config, items):
    """Modify test collection."""
    # Add markers automatically based on test file location
    for item in items:
        if "test_api" in str(item.fspath):
            item.add_marker(pytest.mark.api)
        elif "test_microservices" in str(item.fspath):
            item.add_marker(pytest.mark.microservices)
        elif "test_ai_pipeline" in str(item.fspath):
            item.add_marker(pytest.mark.ai_pipeline)


def pytest_runtest_makereport(item, call):
    """Create test report."""
    if call.when == "call":
        if hasattr(item, "test_result"):
            item.test_result["duration"] = call.duration


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_protocol(item, nextitem):
    """Wrap test execution."""
    yield
    if item.cls is None:
        logger.debug(f"Test {item.name} completed")
