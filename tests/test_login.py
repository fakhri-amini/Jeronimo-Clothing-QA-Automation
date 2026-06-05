from selenium.webdriver.common.by import By

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_login_success(driver):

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

    WebDriverWait(driver, 10).until(
        EC.url_contains("menu")
    )

    assert "menu" in driver.current_url


def test_login_failed(driver):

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
    ).send_keys("salah")
    
    driver.find_element(
        By.ID,
        "login-button"
    ).click()

    error = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(
            (By.ID, "error-message")
        )
    )

    assert error.is_displayed()