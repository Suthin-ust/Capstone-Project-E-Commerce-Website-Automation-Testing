import pytest

from pages.home_page import HomePage
from pages.login_page import LoginPage
from pages.signup_page import SignupPage
from utils.api_helpers import delete_account
from utils.data_factory import build_user

pytestmark = pytest.mark.ui


def test_register_new_user_and_verify_account_created(page, api_client):
    user = build_user()
    try:
        home = HomePage(page).open()
        home.go_to_login()

        login = LoginPage(page)
        login.expect_loaded()
        login.start_signup(user["name"], user["email"])

        signup = SignupPage(page)
        signup.expect_loaded()
        signup.fill_account_information(user)
        signup.submit()

        signup.expect_account_created()
        signup.continue_to_home()
        home.expect_logged_in_as(user["name"])
    finally:
        # Disposable account: remove it so the shared environment stays clean.
        delete_account(api_client, user["email"], user["password"])


def test_register_with_existing_email_shows_error(page, registered_user):
    home = HomePage(page).open()
    home.go_to_login()

    login = LoginPage(page)
    login.start_signup("Duplicate User", registered_user["email"])

    login.expect_email_already_exists()
