"""API Client for making HTTP requests with retry logic and error handling."""

import requests
import httpx
from typing import Any, Dict, Optional, Callable
from datetime import datetime
import json
from loguru import logger
from tenacity import (
    retry,
    stop_after_attempt,
    wait_exponential,
    retry_if_exception_type,
)
from requests.exceptions import RequestException, Timeout, ConnectionError
from core.exceptions import APIException, TimeoutException


class APIClient:
    """Robust API client with retry logic and comprehensive error handling."""
    
    def __init__(
        self,
        base_url: str,
        timeout: int = 10,
        max_retries: int = 3,
        headers: Optional[Dict[str, str]] = None,
    ):
        """Initialize API client.
        
        Args:
            base_url: Base URL for API
            timeout: Request timeout in seconds
            max_retries: Maximum number of retry attempts
            headers: Default headers for all requests
        """
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self.max_retries = max_retries
        self.session = requests.Session()
        self.session.headers.update(headers or {})
        self.request_history = []
    
    def _build_url(self, endpoint: str) -> str:
        """Build full URL from endpoint."""
        if endpoint.startswith("http"):
            return endpoint
        return f"{self.base_url}/{endpoint.lstrip('/')}"
    
    @retry(
        stop=stop_after_attempt(3),
        wait=wait_exponential(multiplier=1, min=2, max=10),
        retry=retry_if_exception_type((ConnectionError, Timeout)),
        reraise=True,
    )
    def _make_request(
        self,
        method: str,
        url: str,
        **kwargs
    ) -> requests.Response:
        """Make HTTP request with retry logic."""
        try:
            logger.debug(f"{method} {url}")
            response = self.session.request(method, url, timeout=self.timeout, **kwargs)
            
            # Log request/response
            self.request_history.append({
                "timestamp": datetime.now().isoformat(),
                "method": method,
                "url": url,
                "status_code": response.status_code,
                "response_time": response.elapsed.total_seconds(),
            })
            
            return response
        except Timeout as e:
            logger.error(f"Request timeout: {url}")
            raise TimeoutException(f"Request to {url} timed out after {self.timeout}s") from e
        except ConnectionError as e:
            logger.error(f"Connection error: {url}")
            raise APIException(f"Failed to connect to {url}") from e
        except RequestException as e:
            logger.error(f"Request failed: {str(e)}")
            raise APIException(f"Request to {url} failed: {str(e)}") from e
    
    def _handle_response(self, response: requests.Response) -> Dict[str, Any]:
        """Handle response and raise exceptions for error status codes."""
        logger.debug(f"Response status: {response.status_code}")
        
        try:
            data = response.json()
        except (ValueError, json.JSONDecodeError):
            data = {"text": response.text, "status_code": response.status_code}
        
        if response.status_code >= 400:
            error_msg = f"API Error {response.status_code}: {data}"
            logger.error(error_msg)
            raise APIException(error_msg)
        
        return data
    
    def get(
        self,
        endpoint: str,
        params: Optional[Dict[str, Any]] = None,
        headers: Optional[Dict[str, str]] = None,
        **kwargs
    ) -> Dict[str, Any]:
        """Make GET request."""
        url = self._build_url(endpoint)
        headers = {**self.session.headers, **(headers or {})}
        response = self._make_request("GET", url, params=params, headers=headers, **kwargs)
        return self._handle_response(response)
    
    def post(
        self,
        endpoint: str,
        json_data: Optional[Dict[str, Any]] = None,
        data: Optional[Any] = None,
        headers: Optional[Dict[str, str]] = None,
        **kwargs
    ) -> Dict[str, Any]:
        """Make POST request."""
        url = self._build_url(endpoint)
        headers = {**self.session.headers, **(headers or {})}
        response = self._make_request(
            "POST",
            url,
            json=json_data,
            data=data,
            headers=headers,
            **kwargs
        )
        return self._handle_response(response)
    
    def put(
        self,
        endpoint: str,
        json_data: Optional[Dict[str, Any]] = None,
        headers: Optional[Dict[str, str]] = None,
        **kwargs
    ) -> Dict[str, Any]:
        """Make PUT request."""
        url = self._build_url(endpoint)
        headers = {**self.session.headers, **(headers or {})}
        response = self._make_request("PUT", url, json=json_data, headers=headers, **kwargs)
        return self._handle_response(response)
    
    def patch(
        self,
        endpoint: str,
        json_data: Optional[Dict[str, Any]] = None,
        headers: Optional[Dict[str, str]] = None,
        **kwargs
    ) -> Dict[str, Any]:
        """Make PATCH request."""
        url = self._build_url(endpoint)
        headers = {**self.session.headers, **(headers or {})}
        response = self._make_request(
            "PATCH",
            url,
            json=json_data,
            headers=headers,
            **kwargs
        )
        return self._handle_response(response)
    
    def delete(
        self,
        endpoint: str,
        headers: Optional[Dict[str, str]] = None,
        **kwargs
    ) -> Dict[str, Any]:
        """Make DELETE request."""
        url = self._build_url(endpoint)
        headers = {**self.session.headers, **(headers or {})}
        response = self._make_request("DELETE", url, headers=headers, **kwargs)
        return self._handle_response(response)
    
    def set_header(self, key: str, value: str) -> None:
        """Set a default header."""
        self.session.headers[key] = value
    
    def set_auth_token(self, token: str, token_type: str = "Bearer") -> None:
        """Set authorization token."""
        self.set_header("Authorization", f"{token_type} {token}")
    
    def get_request_history(self) -> list:
        """Get request history."""
        return self.request_history
    
    def clear_history(self) -> None:
        """Clear request history."""
        self.request_history = []
