"""Cart page (/view_cart)."""
from playwright.sync_api import expect

from pages.base_page import BasePage


class CartPage(BasePage):
    PATH = "/view_cart"

    ROWS = 'table#cart_info_table tbody tr[id^="product-"]'
    EMPTY_CART = "#empty_cart"
    NAME = "td.cart_description h4 a"
    PRICE = "td.cart_price p"
    QUANTITY = "td.cart_quantity button"
    TOTAL = "td.cart_total p.cart_total_price"
    DELETE = "td.cart_delete a.cart_quantity_delete"

    def item_count(self) -> int:
        return self.loc(self.ROWS).count()

    def item_names(self) -> list[str]:
        return [n.strip() for n in self.loc(f"{self.ROWS} {self.NAME}").all_inner_texts()]

    def item_row(self, index: int):
        return self.loc(self.ROWS).nth(index)

    def item_name(self, index: int) -> str:
        return self.item_row(index).locator(self.NAME).inner_text().strip()

    def item_price(self, index: int) -> str:
        return self.item_row(index).locator(self.PRICE).inner_text().strip()

    def item_quantity(self, index: int) -> str:
        return self.item_row(index).locator(self.QUANTITY).inner_text().strip()

    def item_total(self, index: int) -> str:
        return self.item_row(index).locator(self.TOTAL).inner_text().strip()

    def remove_item(self, index: int = 0):
        before = self.item_count()
        self.item_row(index).locator(self.DELETE).click()
        expect(self.loc(self.ROWS)).to_have_count(before - 1)

    def expect_empty(self):
        self.expect_visible(self.EMPTY_CART)
