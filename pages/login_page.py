from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from config.config import LOGIN_URL

class LoginPage(BasePage):

    MAIL_ME_SIGN_IN_CODE_BTN= (By.XPATH, "//*[@type = 'button']")
    ADD_MAIL_FIELD = (By.XPATH, "//*[@type = 'text']")
    CONFIRM_BTN = (By.XPATH, "(//*[@type='button'])[2]")

    def open(self):
        self.open_url(LOGIN_URL)

    def click_ON_MAIL_ME_SIGN_IN_CODE_BTN(self):
        self.actions.click(self.MAIL_ME_SIGN_IN_CODE_BTN)

    def add_text_ADD_MAIL_FIELD(self,text):
        self.actions.send_keys(self.ADD_MAIL_FIELD, text)

    def click_on_CONFIRM_BTN(self):
        self.actions.click(self.CONFIRM_BTN)