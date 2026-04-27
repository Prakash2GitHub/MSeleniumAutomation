from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class LoginPage:
    def __init__(self, driver, timeout=10):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    # Locators
    CONTINUE_WITH_EMAIL = (By.XPATH, "//span[text()='Continue with CES Email']")
    EMAIL_FIELD = (By.XPATH, '//input[@name="loginfmt"]')
    PASSWORD_FIELD = (By.XPATH, '//input[@name="passwd"]')
    SIGN_IN_BUTTON = (By.XPATH, '//input[@type="submit"]')
    CES_BUTTON = (By.XPATH, "//span[contains(normalize-space(),'CES')]")
    LOGO = (By.XPATH, '//*[@alt="CES Logo"]')

    # Actions
    def click_continue_with_email(self):
        self.wait.until(
            EC.element_to_be_clickable(self.CONTINUE_WITH_EMAIL)
        ).click()

    def enter_email(self, email):
        self.wait.until(
            EC.visibility_of_element_located(self.EMAIL_FIELD)
        ).send_keys(email)

    def enter_password(self, password):
        self.wait.until(
            EC.visibility_of_element_located(self.PASSWORD_FIELD)
        ).send_keys(password)

    def click_sign_in(self):
        self.wait.until(
            EC.element_to_be_clickable(self.SIGN_IN_BUTTON)
        ).click()

    def click_cse_button(self):
        self.wait.until(
            EC.element_to_be_clickable(self.CES_BUTTON)
        ).click()

    def is_logo_displayed(self):
        return self.driver.find_element(*self.LOGO).is_displayed()
