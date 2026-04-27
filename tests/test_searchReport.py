from helper.loginHelper import LoginHelper
from pages.searchReport_page import SearchReportPage
from utils.base_test import BaseTest
from pages.login_page import LoginPage
from testData.SearchReport import SEARCH_DATA
import time


class TestSearchReport(BaseTest):

    def test_search_report(self):

        login = LoginHelper(self.driver)
        login_page = LoginPage(self.driver)
        search_page = SearchReportPage(self.driver)

        # Step 1: Login
        login.login()
        assert login_page.is_logo_displayed(), "Logo is NOT displayed"

        # Step 2: Loop using ONLY keys
        for data_type in SEARCH_DATA:

            search_page.clear_and_search_by_type(data_type, SEARCH_DATA)
            time.sleep(2)

            assert search_page.is_report_card_displayed(), f"{data_type}: No results found"

            report_name = search_page.get_report_name()
            print(f"{data_type} Result:", report_name)
            assert report_name, f"{data_type}: Empty report name"










# from helper.loginHelper import LoginHelper
# from pages.searchReport_page import SearchReportPage
# from utils.base_test import BaseTest
# from pages.login_page import LoginPage
# from pages.ReadReport_page import ReadReportPage
# import time
#
#
# class TestSearchReport(BaseTest):
#
#     def test_search_report(self):
#
#         # Constants
#         login = LoginHelper(self.driver)
#         login_page = LoginPage(self.driver)
#         search_page = SearchReportPage(self.driver)
#         readReportPage = ReadReportPage(self.driver)
#
#         search_text = "ERCOT Reliability and Operations Subcommittee"
#
#         # Step 1: Login
#         login.login()
#
#         # Step 2: Verify logo
#         assert login_page.is_logo_displayed(), "Logo is NOT displayed"
#
#         # Step 3: Search report
#         search_page.enter_search_text(search_text)
#         time.sleep(3)
#         assert login_page.is_logo_displayed(), "Logo is NOT displayed"
#         assert search_page.is_report_card_displayed(), "Report card is NOT displayed"
#
#         # Step 4: Get report name
#         report_name = search_page.get_report_name()
#
#         # Step 5: Assertions
#         assert login_page.is_logo_displayed(), "Logo is NOT displayed"
#         assert report_name.strip() != "", "Report name is empty"
#         assert search_text in report_name, \
#             f"Expected '{search_text}' not found in '{report_name}'"
#
#         readReportPage.click_report_name()
#
#         readReportPage.click_table_content_btn()
#
#         readReportPage.click_and_verify_all_context()