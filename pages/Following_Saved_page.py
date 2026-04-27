from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class FollowingSavePage:

    def __init__(self, driver, timeout=10):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    # Locators
    FOLLOW_BTN = (By.XPATH, "//button[normalize-space()='Follow' or normalize-space()='Following']")
    SAVE_BTN = (By.XPATH, "//button[@aria-label='Bookmark article' or @aria-label='Remove bookmark']")

    FOLLOWING_TAB = (By.XPATH, "//a[normalize-space()='Following']")
    SAVED_TAB = (By.XPATH, "//a[normalize-space()='Saved']")


    # ---------- NAVIGATION ----------
    def open_following_section(self):
        self.wait.until(EC.element_to_be_clickable(self.FOLLOWING_TAB)).click()

    def open_saved_section(self):
        self.wait.until(EC.element_to_be_clickable(self.SAVED_TAB)).click()

    def followUnFollowBtnAction(self):
        btn = self.wait.until(EC.element_to_be_clickable(self.FOLLOW_BTN))
        text = btn.text.strip()

        if text == "Follow":
            btn.click()
        elif text == "Following":
            print("Already following - no action needed")

    # ---------- SAVE ----------
    def saveUnSaveBtnAction(self):
        btn = self.wait.until(EC.element_to_be_clickable(self.SAVE_BTN))
        text = btn.text.strip()

        if text == "Save":
            btn.click()
        elif text == "Saved":
            print("Already saved - no action needed")

    def get_save_button_text(self, search_text):

        saveBtn = (
            f"(//div[contains(@class,'min-w-0') and contains(.,'{search_text}')]"
            f"//button//span)[1]"
        )
        element = self.wait.until(
            EC.presence_of_element_located((By.XPATH, saveBtn))
        )
        ActionChains(self.driver).move_to_element(element).perform()
        element = self.wait.until(
            EC.presence_of_element_located((By.XPATH, saveBtn))
        )
        return element.text.strip()

    def get_follow_button_text(self, report_text):
        followingBtn = (
            f"((//h2[contains(text(),'{report_text}')]/ancestor::div[contains(@class,'min-w-0')]//..)[1]"
            f"//button//span)[1]"
        )
        element = self.wait.until(
            EC.visibility_of_element_located((By.XPATH, followingBtn))
        )
        return element.text.strip()
