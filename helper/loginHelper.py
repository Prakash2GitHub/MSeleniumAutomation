from utils.config_read import ConfigReader
from pages.login_page import LoginPage


class LoginHelper:
    def __init__(self, driver):
        self.driver = driver
        self.login_page = LoginPage(driver)

    def login(self):

        # Step 1: Click Continue with Email
        self.login_page.click_continue_with_email()

        # Step 2: Enter Email
        self.login_page.enter_email(ConfigReader.USERNAME)
        self.login_page.click_sign_in()

        # Step 3: Enter Password
        self.login_page.enter_password(ConfigReader.PASSWORD)
        self.login_page.click_sign_in()
        self.login_page.click_sign_in()
        self.login_page.click_cse_button()