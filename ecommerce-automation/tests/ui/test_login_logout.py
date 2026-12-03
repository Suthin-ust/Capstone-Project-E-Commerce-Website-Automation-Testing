import pytest

from config import settings
from pages.home_page import HomePage
from pages.login_page import LoginPage
from utils.data_factory import unique_email

pytestmark = pytest.mark.ui


def test_login_with_valid_credentials(page, registered_user):
    home = HomePage(page).open()
    home.go_to_login()

    LoginPage(page).login(registered_user["email"], registered_user["password"])

    home.expect_logged_in_as(registered_user["name"])


def test_login_with_invalid_credentials_shows_error(page):
    home = HomePage(page).open()
    home.go_to_login()

    login = LoginPage(page)
    login.login(unique_email(), "WrongPassword!1")

    login.expect_login_error()


def test_logout_returns_user_to_login_page(page, registered_user):
    home = HomePage(page).open()
    home.go_to_login()
    LoginPage(page).login(registered_user["email"], registered_user["password"])
    home.expect_logged_in_as(registered_user["name"])

    home.logout()

    home.expect_logged_out()
    LoginPage(page).expect_loaded()
