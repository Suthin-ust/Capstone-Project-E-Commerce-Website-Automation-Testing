import pytest

from pages.home_page import HomePage

pytestmark = pytest.mark.ui


def test_home_page_loads_successfully(page):
    home = HomePage(page).open()
    home.is_loaded()
