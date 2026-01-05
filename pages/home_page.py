from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from config.config import LOGIN_URL, HOMEPAGE_URL


class HomePage(BasePage):

    EXTERNAL_ORDERS_BTN= (By.XPATH, "//*[@class='text-[0.9375rem] font-medium' and text() = 'External Orders']")
    CONFIRM_BTN = (By.XPATH, "//*[@type = 'button']")

    def open(self):
        self.open_url(HOMEPAGE_URL)

    def click_ON_EXTERNAL_ORDERS_BTN(self):
        self.actions.click(self.EXTERNAL_ORDERS_BTN)