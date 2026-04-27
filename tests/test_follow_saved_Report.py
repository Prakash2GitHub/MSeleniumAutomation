from helper.loginHelper import LoginHelper
from pages.searchReport_page import SearchReportPage
from utils.base_test import BaseTest
from pages.login_page import LoginPage
from pages.Following_Saved_page import FollowingSavePage
import time

class TestFollowSavedReport(BaseTest):

    def test_search_report(self):

        # Constants
        login = LoginHelper(self.driver)
        login_page = LoginPage(self.driver)
        search_page = SearchReportPage(self.driver)
        following_Page = FollowingSavePage(self.driver)

        search_text = "ERCOT Reliability and Operations Subcommittee"

        # Step 1: Login
        login.login()

        # Step 2: Verify logo
        assert login_page.is_logo_displayed(), "Logo is NOT displayed"

        # Step 3: Search report
        search_page.enter_search_text(search_text)

        time.sleep(3)

        assert login_page.is_logo_displayed(), "Logo is NOT displayed"
        assert search_page.is_report_card_displayed(), "Report card is NOT displayed"

        # Step 4: Get report name
        report_name = search_page.get_report_name()

        # Step 5: Assertions
        assert login_page.is_logo_displayed(), "Logo is NOT displayed"
        assert report_name.strip() != "", "Report name is empty"
        assert search_text in report_name, \
            f"Expected '{search_text}' not found in '{report_name}'"

        search_page.hover_on_report_card()
        time.sleep(2)

        following_Page.saveUnSaveBtnAction()

        following_Page.followUnFollowBtnAction()

        following_Page.open_following_section()
        time.sleep(2)
        follow_status = following_Page.get_follow_button_text(search_text)
        print("Status:", follow_status)
        assert follow_status in "Following", "Invalid follow status"

        following_Page.open_saved_section()
        time.sleep(2)
        saved_status = following_Page.get_save_button_text(search_text)
        print("Status:", saved_status)
        assert saved_status in "Unsave", "Invalid saved status"


