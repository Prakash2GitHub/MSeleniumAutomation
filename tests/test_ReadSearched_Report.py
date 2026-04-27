from helper.loginHelper import LoginHelper
from pages.searchReport_page import SearchReportPage
from utils.base_test import BaseTest
from pages.login_page import LoginPage
from pages.ReadReport_page import ReadReportPage
import time


class TestSearchReport(BaseTest):

    def test_search_report(self):

        # Constants
        login = LoginHelper(self.driver)
        login_page = LoginPage(self.driver)
        search_page = SearchReportPage(self.driver)
        readReportPage = ReadReportPage(self.driver)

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

        #Step 6: click on searched report name
        readReportPage.click_report_name()

        #Step 7: Click on tabel content
        readReportPage.click_table_content_btn()

        #Step: Click and verify all contents
        readReportPage.click_and_verify_all_context()


