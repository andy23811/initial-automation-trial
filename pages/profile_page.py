# from selenium.webdriver.common.by import By
# from pages.base_page import BasePage
# from config.config import LOGIN_URL
#
# class LoginPage(BasePage):
#
#     USERNAME = (By.ID, "username")
#     PASSWORD = (By.ID, "password")
#     LOGIN_BTN = (By.ID, "loginBtn")
#
#     def open(self):
#         self.open_url(LOGIN_URL)
#
#     def login(self, username, password):
#         self.actions.send_keys(self.USERNAME, username, "Username field")
#         self.actions.send_keys(self.PASSWORD, password, "Password field")
#         self.actions.click(self.LOGIN_BTN, "Login button")
