import pytest

from utils.api_client import ApiClient
from utils.api_helpers import (
    create_account,
    delete_account,
    get_user_by_email,
    update_account,
)
from utils.data_factory import build_user


@pytest.fixture
def api_user(api_client: ApiClient):
    """A disposable account created by each test. The fixture removes it again, even on failure."""
    user = build_user()
    yield user
    delete_account(api_client, user["email"], user["password"])


pytestmark = pytest.mark.api


def test_create_user_account(api_client: ApiClient, api_user):
    response = create_account(api_client, api_user)

    body = ApiClient.json_body(response)
    assert body["responseCode"] == 201
    assert body["message"] == "User created!"


def test_create_account_with_existing_email_returns_400(api_client: ApiClient, api_user):
    assert ApiClient.json_body(create_account(api_client, api_user))["responseCode"] == 201

    body = ApiClient.json_body(create_account(api_client, api_user))

    assert body["responseCode"] == 400
    assert body["message"] == "Email already exists!"


def test_get_user_details_by_email(api_client: ApiClient, api_user):
    create_account(api_client, api_user)

    response = get_user_by_email(api_client, api_user["email"])

    body = ApiClient.json_body(response)
    assert body["responseCode"] == 200
    user = body["user"]
    assert user["email"] == api_user["email"]
    assert user["name"] == api_user["name"]
    assert user["city"] == api_user["city"]


def test_update_user_account(api_client: ApiClient, api_user):
    create_account(api_client, api_user)
    api_user["city"] = "Vancouver"
    api_user["company"] = "Updated Automation Lab"

    body = ApiClient.json_body(update_account(api_client, api_user))
    assert body["responseCode"] == 200
    assert body["message"] == "User updated!"

    details = ApiClient.json_body(get_user_by_email(api_client, api_user["email"]))["user"]
    assert details["city"] == "Vancouver"
    assert details["company"] == "Updated Automation Lab"


def test_delete_user_account(api_client: ApiClient):
    user = build_user()
    create_account(api_client, user)

    body = ApiClient.json_body(delete_account(api_client, user["email"], user["password"]))

    assert body["responseCode"] == 200
    assert body["message"] == "Account deleted!"
