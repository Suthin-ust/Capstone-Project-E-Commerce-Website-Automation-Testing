"""Home page: header navigation, category and brand sidebar, newsletter subscription."""
import re

from playwright.sync_api import expect

from pages.base_page import BasePage


class HomePage(BasePage):
    PATH = "/"

    LOGO = 'img[alt="Website for automation practice"]'
    SLIDER = "#slider"
    NAV_SIGNUP_LOGIN = 'a[href="/login"]'
    NAV_PRODUCTS = 'a[href="/products"]'
    NAV_CART = 'a[href="/view_cart"]'
    NAV_LOGOUT = 'a[href="/logout"]'
    NAV_DELETE_ACCOUNT = 'a[href="/delete_account"]'
    LOGGED_IN_AS = 'a:has-text("Logged in as")'
    SUBSCRIPTION_EMAIL = "#susbscribe_email"
    SUBSCRIBE_BUTTON = "#subscribe"
    SUBSCRIBE_SUCCESS = "#success-subscribe"

    def is_loaded(self):
        expect(self.page).to_have_title(re.compile("Automation Exercise", re.IGNORECASE))
        self.expect_visible(self.LOGO)
        self.expect_visible(self.SLIDER)

    def go_to_login(self):
        self.click(self.NAV_SIGNUP_LOGIN)

    def go_to_products(self):
        self.click(self.NAV_PRODUCTS)

    def go_to_cart(self):
        self.click(self.NAV_CART)

    def logout(self):
        self.click(self.NAV_LOGOUT)

    def expect_logged_in_as(self, name: str):
        expect(self.loc(self.LOGGED_IN_AS).first).to_contain_text(name)

    def expect_logged_out(self):
        expect(self.loc(self.NAV_SIGNUP_LOGIN).first).to_be_visible()

    def open_category(self, category: str, sub_category: str):
        """Expand a category in the left sidebar and open a sub-category, e.g. Women > Dress."""
        self.click(f'a[href="#{category}"]')
        self.click(f'#{category} a:has-text("{sub_category}")')

    def expect_category_heading(self, category: str, sub_category: str):
        pattern = re.compile(rf"{category}\s*-\s*{sub_category}\s*Products", re.IGNORECASE)
        expect(self.loc("h2.title").first).to_have_text(pattern)

    def open_brand(self, brand: str):
        self.click(f'.brands-name a[href="/brand_products/{brand}"]')

    def expect_brand_heading(self, brand: str):
        pattern = re.compile(rf"Brand\s*-\s*{re.escape(brand)}\s*Products", re.IGNORECASE)
        expect(self.loc("h2.title").first).to_have_text(pattern)

    def subscribe(self, email: str):
        self.loc(self.SUBSCRIPTION_EMAIL).scroll_into_view_if_needed()
        self.fill(self.SUBSCRIPTION_EMAIL, email)
        self.click(self.SUBSCRIBE_BUTTON)

    def expect_subscription_success(self):
        self.expect_visible(self.SUBSCRIBE_SUCCESS)
