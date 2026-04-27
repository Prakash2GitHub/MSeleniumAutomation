from utils.driver_factory import DriverFactory
from utils.config_read import ConfigReader


class BaseTest:

    def setup_method(self):
        self.driver = DriverFactory.get_driver()
        self.driver.maximize_window()

        # Implicit wait applied globally (DOM-level only)
        self.driver.implicitly_wait(ConfigReader.IMPLICIT_WAIT)

        self.driver.get(ConfigReader.BASE_URL)

    def teardown_method(self):
        self.driver.quit()