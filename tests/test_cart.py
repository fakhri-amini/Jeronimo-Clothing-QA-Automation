from selenium.webdriver.common.by import By

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def login(driver):

    driver.get("http://127.0.0.1:5000")

    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(
            (By.ID, "username")
        )
    )

    driver.find_element(
        By.ID,
        "username"
    ).send_keys("admin")

    driver.find_element(
        By.ID,
        "password"
    ).send_keys("1234")

    driver.find_element(
        By.ID,
        "login-button"
    ).click()


def test_add_to_cart(driver):

    login(driver)

    driver.find_element(
        By.ID,
        "add-cart-1"
    ).click()

    driver.find_element(
        By.ID,
        "view-cart-btn"
    ).click()

    cart_item = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(
            (By.ID, "cart-item-1")
        )
    )

    assert cart_item.is_displayed()


def test_remove_cart_item(driver):

    login(driver)

    driver.find_element(
        By.ID,
        "add-cart-1"
    ).click()

    driver.find_element(
        By.ID,
        "view-cart-btn"
    ).click()

    driver.find_element(
        By.ID,
        "remove-item-1"
    ).click()

    assert "Kaos Merah" not in driver.page_source


def test_cart_total(driver):

    login(driver)

    driver.find_element(
        By.ID,
        "add-cart-1"
    ).click()

    driver.find_element(
        By.ID,
        "view-cart-btn"
    ).click()

    total = driver.find_element(
        By.ID,
        "cart-total"
    ).text

    assert "30000" in total