from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from utils.config_read import ConfigReader

class DriverFactory:

    @staticmethod
    def get_driver():

        if ConfigReader.BROWSER.lower() == "chrome":
            options = webdriver.ChromeOptions()

            if ConfigReader.HEADLESS == "true":
                options.add_argument("--headless=new")

            options.add_argument("--start-maximized")

            driver = webdriver.Chrome(
                service=Service(ChromeDriverManager().install()),
                options=options
            )

            return driver

        else:
            raise Exception(f"Browser not supported: {ConfigReader.BROWSER}")