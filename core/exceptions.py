"""Core utilities and base classes for test framework."""

from typing import Any, Dict, Optional
from loguru import logger
import json


class BaseException(Exception):
    """Base exception for framework."""
    pass


class APIException(BaseException):
    """Exception for API-related errors."""
    pass


class ConfigException(BaseException):
    """Exception for configuration errors."""
    pass


class DatabaseException(BaseException):
    """Exception for database-related errors."""
    pass


class TimeoutException(BaseException):
    """Exception for timeout errors."""
    pass


def setup_logger(name: str, level: str = "INFO") -> logger:
    """
    Setup logger with name and level.
    
    Args:
        name: Logger name
        level: Log level (DEBUG, INFO, WARNING, ERROR, CRITICAL)
    
    Returns:
        Configured logger instance
    """
    log_config = {
        "handlers": [
            {
                "sink": f"logs/{name}.log",
                "format": "{time:YYYY-MM-DD HH:mm:ss} | {level: <8} | {name} | {function}:{line} | {message}",
                "level": level,
            },
            {
                "sink": lambda msg: print(msg, end=""),
                "format": "{time:YYYY-MM-DD HH:mm:ss} | {level: <8} | {message}",
                "level": level,
            },
        ]
    }
    return logger.bind(name=name)


def log_response(response: Dict[str, Any], title: str = "Response") -> None:
    """Log API response with pretty formatting."""
    logger.info(f"\n{title}:\n{json.dumps(response, indent=2)}")


def log_request(method: str, url: str, headers: Dict = None, data: Dict = None) -> None:
    """Log API request with details."""
    logger.info(f"Request: {method} {url}")
    if headers:
        logger.debug(f"Headers: {json.dumps(headers, indent=2)}")
    if data:
        logger.debug(f"Body: {json.dumps(data, indent=2)}")
