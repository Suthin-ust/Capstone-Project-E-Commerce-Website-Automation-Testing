import pytest

from utils.api_client import ApiClient
from utils.api_helpers import create_account, delete_account, verify_login
from utils.data_factory import build_user, unique_email

pytestmark = pytest.mark.api


def test_verify_login_with_valid_credentials(api_client: ApiClient, registered_user):
    response = verify_login(api_client, registered_user["email"], registered_user["password"])

    body = ApiClient.json_body(response)
    assert body["responseCode"] == 200
    assert body["message"] == "User exists!"


def test_verify_login_with_invalid_credentials_returns_404(api_client: ApiClient):
    response = verify_login(api_client, unique_email(), "WrongPassword!1")

    body = ApiClient.json_body(response)
    assert body["responseCode"] == 404
    assert body["message"] == "User not found!"


@pytest.mark.parametrize(
    "payload",
    [
        {"password": "Test@12345"},  # email missing
        {"email": "missing.password@example.com"},  # password missing
        {},  # both missing
    ],
    ids=["missing-email", "missing-password", "missing-both"],
)
def test_verify_login_without_required_fields_returns_400(api_client: ApiClient, payload):
    response = api_client.post("/api/verifyLogin", data=payload)

    body = ApiClient.json_body(response)
    assert body["responseCode"] == 400
    assert "email or password parameter is missing" in body["message"]


def test_verify_login_after_account_deleted_returns_404(api_client: ApiClient):
    user = build_user()

    assert ApiClient.json_body(create_account(api_client, user))["responseCode"] == 201
    assert delete_account(api_client, user["email"], user["password"]).status_code in (200, 404)

    body = ApiClient.json_body(verify_login(api_client, user["email"], user["password"]))
    assert body["responseCode"] == 404
    assert body["message"] == "User not found!"
