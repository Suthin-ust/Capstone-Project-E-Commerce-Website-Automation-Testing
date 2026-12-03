import pytest

from pages.home_page import HomePage
from pages.product_detail_page import ProductDetailPage
from pages.products_page import ProductsPage

pytestmark = pytest.mark.ui


def test_navigate_to_products_page(page):
    HomePage(page).open().go_to_products()

    products = ProductsPage(page)
    products.expect_loaded()
    assert products.product_count() > 0, "All Products page shows no products"


@pytest.mark.parametrize("term", ["Top", "Tshirt"])
def test_search_product_returns_matching_results(page, term):
    products = ProductsPage(page).open()
    products.search(term)

    assert products.product_count() > 0, f"No results for search term {term!r}"
    products.expect_some_names_match(term)


def test_view_product_details(page):
    ProductsPage(page).open()
    products = ProductsPage(page)
    products.expect_loaded()
    expected_name = products.product_names()[0]

    products.open_product_details(0)

    detail = ProductDetailPage(page)
    assert "/product_details/" in page.url
    assert detail.name() == expected_name
    assert detail.price(), "Price is missing on the product details page"
    info = detail.details()
    for field in ("Category", "Availability", "Condition", "Brand"):
        assert field in info and info[field], f"Product detail field {field!r} is missing or empty: {info}"
