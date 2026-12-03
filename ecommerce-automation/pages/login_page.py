"""Signup / Login page (/login)."""
from playwright.sync_api import expect

from pages.base_page import BasePage


class LoginPage(BasePage):
    PATH = "/login"

    LOGIN_HEADING = 'h2:has-text("Login to your account")'
    LOGIN_EMAIL = 'input[data-qa="login-email"]'
    LOGIN_PASSWORD = 'input[data-qa="login-password"]'
    LOGIN_BUTTON = 'button[data-qa="login-button"]'
    SIGNUP_NAME = 'input[data-qa="signup-name"]'
    SIGNUP_EMAIL = 'input[data-qa="signup-email"]'
    SIGNUP_BUTTON = 'button[data-qa="signup-button"]'
    LOGIN_ERROR_TEXT = "Your email or password is incorrect!"
    EMAIL_EXISTS_TEXT = "Email Address already exist!"

    def expect_loaded(self):
        self.expect_visible(self.LOGIN_HEADING)

    def login(self, email: str, password: str):
        self.fill(self.LOGIN_EMAIL, email)
        self.fill(self.LOGIN_PASSWORD, password)
        self.click(self.LOGIN_BUTTON)

    def expect_login_error(self):
        expect(self.page.get_by_text(self.LOGIN_ERROR_TEXT)).to_be_visible()

    def start_signup(self, name: str, email: str):
        """Fill the 'New User Signup!' form. Successful submit moves to the account-details page."""
        self.fill(self.SIGNUP_NAME, name)
        self.fill(self.SIGNUP_EMAIL, email)
        self.click(self.SIGNUP_BUTTON)

    def expect_email_already_exists(self):
        expect(self.page.get_by_text(self.EMAIL_EXISTS_TEXT)).to_be_visible()
