import pytest
from helper.loginHelper import LoginHelper
from utils.base_test import BaseTest
from pages.login_page import LoginPage


class TestLogin(BaseTest):

    def test_login(self):

        login = LoginHelper(self.driver)
        login_page = LoginPage(self.driver)

        # Step 1: Login
        login.login()
        # Step 2: Verify logo
        assert login_page.is_logo_displayed(), "Logo is NOT displayed"

        #efforst [setup+login 1.30hrs, all scripts+POM+Assertion: 5:30hrs]