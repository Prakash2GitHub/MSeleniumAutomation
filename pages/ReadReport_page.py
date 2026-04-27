from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from pages.searchReport_page import SearchReportPage


class ReadReportPage(SearchReportPage):

    def __init__(self, driver, timeout=10):
        super().__init__(driver, timeout)

    # Locators
    CONTEXT_OF_REPORT = (
        By.XPATH,
        "//li[contains(@class,'ml-0')]"
    )

    REPORT_HEADER = (
        By.XPATH,
        "//h2[contains(@class,'text-3xl') and contains(@class,'font-bold')]"
    )

    READ_TABLE_CONTENT_BTN = (
        By.XPATH,
        "(//button[@aria-label='Close table of contents' or contains(@aria-label,'table')])[1]"
    )

    # ---------- ACTIONS ----------

    def click_report_name(self):
        self.wait.until(
            EC.element_to_be_clickable(self.REPORT_NAME)
        ).click()

    def click_table_content_btn(self):
        self.wait.until(
            EC.element_to_be_clickable(self.READ_TABLE_CONTENT_BTN)
        ).click()

    def get_context_of_report(self):
        return self.wait.until(
            EC.presence_of_all_elements_located(self.CONTEXT_OF_REPORT)
        )

    def get_report_header(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.REPORT_HEADER)
        ).text

    def click_and_verify_all_context(self):
        items_count = 5
        for i in range(items_count):
            items = self.get_context_of_report()
            item = items[i]
            item.click()
            header = self.get_report_header()
            assert header.strip() != "", "Header is empty"