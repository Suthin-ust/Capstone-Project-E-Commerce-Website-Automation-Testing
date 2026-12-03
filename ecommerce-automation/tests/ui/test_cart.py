import pytest

from pages.cart_page import CartPage
from pages.product_detail_page import ProductDetailPage
from pages.products_page import ProductsPage

pytestmark = pytest.mark.ui


def test_add_product_to_cart_from_listing(page):
    products = ProductsPage(page).open()
    products.expect_loaded()
    product_name = products.product_names()[0]

    products.add_product_to_cart(0)
    products.view_cart_from_modal()

    cart = CartPage(page)
    assert cart.item_count() == 1, f"Expected 1 cart line, found {cart.item_count()}"
    assert cart.item_names() == [product_name]


def test_verify_product_details_and_quantity_in_cart(page):
    detail = ProductDetailPage(page).open_product(1)
    product_name = detail.name()
    product_price = detail.price()

    detail.set_quantity(4)
    detail.add_to_cart()
    detail.view_cart_from_modal()

    cart = CartPage(page)
    assert cart.item_count() == 1
    assert cart.item_name(0) == product_name
    assert cart.item_price(0) == product_price
    assert cart.item_quantity(0) == "4"


def test_remove_product_from_cart(page):
    products = ProductsPage(page).open()
    products.expect_loaded()
    products.add_product_to_cart(0)
    products.view_cart_from_modal()

    cart = CartPage(page)
    assert cart.item_count() == 1
    cart.remove_item(0)

    cart.expect_empty()
