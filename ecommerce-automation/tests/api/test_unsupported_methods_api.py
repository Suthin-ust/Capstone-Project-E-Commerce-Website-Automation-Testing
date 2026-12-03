"""Negative tests: documented unsupported HTTP methods return the documented error response."""
import pytest

from utils.api_client import ApiClient

pytestmark = pytest.mark.api


@pytest.mark.parametrize(
    "method, path",
    [
        ("POST", "/api/productsList"),
        ("PUT", "/api/brandsList"),
    ],
)
def test_unsupported_method_returns_405(api_client: ApiClient, method, path):
    response = api_client.request(method, path)

    body = ApiClient.json_body(response)
    assert body["responseCode"] == 405, f"{method} {path} returned {body}"
    assert body["message"] == "This request method is not supported."
