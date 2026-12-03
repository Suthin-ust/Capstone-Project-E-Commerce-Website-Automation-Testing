"""Base Page Object: shared navigation and element helpers."""
from playwright.sync_api import Locator, Page, expect

from config import settings


class BasePage:
    PATH = "/"

    def __init__(self, page: Page):
        self.page = page

    def open(self):
        self.page.goto(f"{settings.BASE_URL}{self.PATH}", wait_until="domcontentloaded")
        return self

    def loc(self, selector: str) -> Locator:
        return self.page.locator(selector)

    def click(self, selector: str):
        self.loc(selector).first.click()

    def fill(self, selector: str, value: str):
        self.loc(selector).first.fill(value)

    def expect_visible(self, selector: str):
        expect(self.loc(selector).first).to_be_visible()

    def expect_url_path(self, path: str):
        expect(self.page).to_have_url(f"{settings.BASE_URL}{path}")
