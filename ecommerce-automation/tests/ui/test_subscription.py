import pytest

from pages.home_page import HomePage
from utils.data_factory import unique_email

pytestmark = pytest.mark.ui


def test_newsletter_subscription_succeeds(page):
    home = HomePage(page).open()

    home.subscribe(unique_email())

    home.expect_subscription_success()
