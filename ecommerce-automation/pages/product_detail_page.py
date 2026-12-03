"""Product details page (/product_details/<id>)."""
from playwright.sync_api import expect

from config import settings
from pages.base_page import BasePage


class ProductDetailPage(BasePage):
    NAME = ".product-information h2"
    INFO_PARAGRAPHS = ".product-information p"
    PRICE = ".product-information span span"
    QUANTITY_INPUT = "#quantity"
    ADD_TO_CART_BUTTON = "button.cart"
    MODAL = "#cartModal"
    MODAL_VIEW_CART = '#cartModal a[href="/view_cart"]'

    def __init__(self, page):
        super().__init__(page)
        self.product_id = None

    def open_product(self, product_id: int):
        self.product_id = product_id
        self.page.goto(f"{settings.BASE_URL}/product_details/{product_id}", wait_until="domcontentloaded")
        self.expect_visible(self.NAME)
        return self

    def name(self) -> str:
        return self.loc(self.NAME).first.inner_text().strip()

    def price(self) -> str:
        return self.loc(self.PRICE).first.inner_text().strip()

    def details(self) -> dict:
        """Return the info block as a dict, e.g. {'Category': 'Women > Dress', 'Brand': 'Polo', ...}."""
        result = {}
        for text in self.loc(self.INFO_PARAGRAPHS).all_inner_texts():
            if ":" in text:
                key, value = text.split(":", 1)
                result[key.strip()] = value.strip()
        return result

    def set_quantity(self, quantity: int):
        self.fill(self.QUANTITY_INPUT, str(quantity))

    def add_to_cart(self):
        self.click(self.ADD_TO_CART_BUTTON)
        expect(self.loc(self.MODAL)).to_be_visible()

    def view_cart_from_modal(self):
        self.click(self.MODAL_VIEW_CART)
