from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class SearchReportPage:
    def __init__(self, driver, timeout=10):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    # Locators
    SEARCH_REPORT_FIELD = (
        By.XPATH,
        '//input[@placeholder="Search through reports using title, topics, report content(pdftext) ..."]'
    )

    REPORT_CARD = (
        By.XPATH,
        '(//div[@class="ml-14 min-w-0"])[1]'
    )

    REPORT_NAME = (
        By.XPATH,
        "(//h2[contains(@class,'font-bold')])[1]"
    )

    # FOLLOW_BTN = (By.XPATH, "//button[normalize-space()='Follow' or normalize-space()='Following']")
    # SAVE_BTN = (By.XPATH, "//button[@aria-label='Bookmark article' or @aria-label='Remove bookmark']")
    # FOLLOWING_SECTION = (By.XPATH, "//a[normalize-space()='Following']")
    # SAVED_SECTION = (By.XPATH, "//a[normalize-space()='Saved']")

    # Actions
    def enter_search_text(self, text):
        search_box = self.wait.until(
            EC.visibility_of_element_located(self.SEARCH_REPORT_FIELD)
        )
        search_box.clear()
        search_box.send_keys(text)

    # ✔ WAIT + RETURN REPORT CARD
    def wait_for_report_card(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.REPORT_CARD)
        )

    # ✔ CHECK IF DISPLAYED (NEW METHOD ADDED)
    def is_report_card_displayed(self):
        try:
            element = self.wait_for_report_card()
            return element.is_displayed()
        except:
            return False

    def get_report_name(self):
        # Wait for report card
        self.wait_for_report_card()

        # Wait for report name
        element = self.wait.until(
            EC.visibility_of_element_located(self.REPORT_NAME)
        )

        self.wait.until(lambda d: element.text.strip() != "")
        return element.text

    def clear_and_search_by_type(self, data_type, data_file):
        value = data_file[data_type]

        search_box = self.wait.until(
            EC.visibility_of_element_located(self.SEARCH_REPORT_FIELD)
        )
        search_box.clear()
        search_box.send_keys(value)

        self.wait_for_report_card()
        return value

    def hover_on_report_card(self):
        element = self.wait.until(
            EC.visibility_of_element_located(self.REPORT_CARD)
        )

        ActionChains(self.driver).move_to_element(element).perform()