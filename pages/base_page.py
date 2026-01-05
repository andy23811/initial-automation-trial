from core.driver_actions import DriverActions


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.actions = DriverActions(driver)

    def open_url(self, url):
        self.driver.get(url)
