import pytest
import time
from core.driver_factory import create_driver
from pages.login_page import LoginPage


@pytest.fixture(scope="function")
def driver():
    driver = create_driver()
    login_page = LoginPage(driver)
    login_page.open()
    login_page.click_ON_MAIL_ME_SIGN_IN_CODE_BTN()
    login_page.add_text_ADD_MAIL_FIELD("andrew.albert@trufinance.app")
    time.sleep(1)
    # login_page.click_on_CONFIRM_BTN()
    yield driver


    # driver.quit()
