"""Thin wrapper around requests that adds base URL, timeouts and JSON parsing."""
import requests

from config import settings


class ApiClient:
    def __init__(self, base_url: str = settings.API_BASE_URL, timeout: int = settings.API_TIMEOUT_S):
        self.base_url = base_url
        self.timeout = timeout
        self.session = requests.Session()

    def request(self, method: str, path: str, **kwargs) -> requests.Response:
        kwargs.setdefault("timeout", self.timeout)
        return self.session.request(method, f"{self.base_url}{path}", **kwargs)

    def get(self, path: str, **kwargs) -> requests.Response:
        return self.request("GET", path, **kwargs)

    def post(self, path: str, **kwargs) -> requests.Response:
        return self.request("POST", path, **kwargs)

    def put(self, path: str, **kwargs) -> requests.Response:
        return self.request("PUT", path, **kwargs)

    def delete(self, path: str, **kwargs) -> requests.Response:
        return self.request("DELETE", path, **kwargs)

    @staticmethod
    def json_body(response: requests.Response) -> dict:
        """Parse the body as JSON, failing with a clear message if the server returned something else."""
        try:
            return response.json()
        except ValueError as exc:
            raise AssertionError(
                f"Response is not JSON (HTTP {response.status_code}): {response.text[:300]!r}"
            ) from exc
