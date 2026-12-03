"""All Products page (/products): search, product listing and add-to-cart from the listing."""
import re

from playwright.sync_api import expect

from pages.base_page import BasePage


class ProductsPage(BasePage):
    PATH = "/products"

    ALL_PRODUCTS_HEADING = 'h2:has-text("All Products")'
    SEARCHED_HEADING = 'h2:has-text("Searched Products")'
    SEARCH_INPUT = "#search_product"
    SEARCH_BUTTON = "#submit_search"
    PRODUCT_CARD = ".features_items .product-image-wrapper"
    PRODUCT_NAME = ".productinfo p"
    VIEW_PRODUCT_LINK = 'a[href^="/product_details/"]'
    ADD_TO_CART_LINK = "a.add-to-cart"
    MODAL = "#cartModal"
    MODAL_VIEW_CART = '#cartModal a[href="/view_cart"]'
    MODAL_CONTINUE = "#cartModal button.close-modal"

    def expect_loaded(self):
        self.expect_visible(self.ALL_PRODUCTS_HEADING)

    def search(self, term: str):
        self.fill(self.SEARCH_INPUT, term)
        self.click(self.SEARCH_BUTTON)
        self.expect_visible(self.SEARCHED_HEADING)

    def product_count(self) -> int:
        return self.loc(self.PRODUCT_CARD).count()

    def product_names(self) -> list[str]:
        return [name.strip() for name in self.loc(f"{self.PRODUCT_CARD} {self.PRODUCT_NAME}").all_inner_texts()]

    def expect_some_names_match(self, term: str):
        """The site's search is fuzzy, so require at least one result whose name contains the term."""
        names = self.product_names()
        assert names, f"No products returned for search term {term!r}"

        def normalise(text: str) -> str:
            return re.sub(r"[\s\-]", "", text.lower())

        assert any(normalise(term) in normalise(n) for n in names), (
            f"No result name contains {term!r}: {names}"
        )

    def open_product_details(self, index: int = 0):
        self.loc(self.PRODUCT_CARD).nth(index).locator(self.VIEW_PRODUCT_LINK).first.click()

    def add_product_to_cart(self, index: int = 0):
        card = self.loc(self.PRODUCT_CARD).nth(index)
        card.hover()
        card.locator(self.ADD_TO_CART_LINK).first.click()
        self.expect_visible(self.MODAL)

    def continue_shopping(self):
        self.click(self.MODAL_CONTINUE)
        expect(self.loc(self.MODAL)).to_be_hidden()

    def view_cart_from_modal(self):
        self.click(self.MODAL_VIEW_CART)
        expect(self.page).to_have_url(re.compile(r"/view_cart$"))
