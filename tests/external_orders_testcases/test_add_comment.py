import allure
from pages.external_orders_page import ExternalOrders

@allure.feature("Comment section")
@allure.story("Add comment")
@allure.testcase("User is able to add comment")

def test_add_comment(driver):
    external_orders = ExternalOrders(driver)
    external_orders.open()

    # assert "Dashboard" in driver.title
