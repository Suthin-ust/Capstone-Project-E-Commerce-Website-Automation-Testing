import pytest

from pages.home_page import HomePage

pytestmark = pytest.mark.ui


@pytest.mark.parametrize(
    "category, sub_category",
    [("Women", "Dress"), ("Men", "Tshirts")],
)
def test_navigate_product_categories(page, category, sub_category):
    home = HomePage(page).open()

    home.open_category(category, sub_category)

    home.expect_category_heading(category, sub_category)


@pytest.mark.parametrize("brand", ["Polo", "Madame"])
def test_navigate_product_brands(page, brand):
    home = HomePage(page).open()

    home.open_brand(brand)

    home.expect_brand_heading(brand)
