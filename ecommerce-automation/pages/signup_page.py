"""Account details form (/signup) and the 'Account Created!' confirmation."""
from playwright.sync_api import expect

from pages.base_page import BasePage


class SignupPage(BasePage):
    PATH = "/signup"

    ACCOUNT_INFO_HEADING = 'b:has-text("Enter Account Information")'
    TITLE_MR = "#id_gender1"
    TITLE_MRS = "#id_gender2"
    PASSWORD = 'input[data-qa="password"]'
    DAY = 'select[data-qa="days"]'
    MONTH = 'select[data-qa="months"]'
    YEAR = 'select[data-qa="years"]'
    FIRST_NAME = 'input[data-qa="first_name"]'
    LAST_NAME = 'input[data-qa="last_name"]'
    COMPANY = 'input[data-qa="company"]'
    ADDRESS1 = 'input[data-qa="address"]'
    ADDRESS2 = 'input[data-qa="address2"]'
    COUNTRY = 'select[data-qa="country"]'
    STATE = 'input[data-qa="state"]'
    CITY = 'input[data-qa="city"]'
    ZIPCODE = 'input[data-qa="zipcode"]'
    MOBILE = 'input[data-qa="mobile_number"]'
    CREATE_ACCOUNT_BUTTON = 'button[data-qa="create-account"]'
    ACCOUNT_CREATED_HEADING = 'h2[data-qa="account-created"]'
    CONTINUE_BUTTON = 'a[data-qa="continue-button"]'

    def expect_loaded(self):
        self.expect_visible(self.ACCOUNT_INFO_HEADING)

    def fill_account_information(self, user: dict):
        self.click(self.TITLE_MR if user["title"] == "Mr" else self.TITLE_MRS)
        self.fill(self.PASSWORD, user["password"])
        self.loc(self.DAY).select_option(user["day"])
        self.loc(self.MONTH).select_option(user["month"])
        self.loc(self.YEAR).select_option(user["year"])
        self.fill(self.FIRST_NAME, user["first_name"])
        self.fill(self.LAST_NAME, user["last_name"])
        self.fill(self.COMPANY, user["company"])
        self.fill(self.ADDRESS1, user["address1"])
        self.fill(self.ADDRESS2, user["address2"])
        self.loc(self.COUNTRY).select_option(user["country"])
        self.fill(self.STATE, user["state"])
        self.fill(self.CITY, user["city"])
        self.fill(self.ZIPCODE, user["zipcode"])
        self.fill(self.MOBILE, user["mobile_number"])

    def submit(self):
        self.click(self.CREATE_ACCOUNT_BUTTON)

    def expect_account_created(self):
        expect(self.loc(self.ACCOUNT_CREATED_HEADING).first).to_have_text("Account Created!")

    def continue_to_home(self):
        self.click(self.CONTINUE_BUTTON)
