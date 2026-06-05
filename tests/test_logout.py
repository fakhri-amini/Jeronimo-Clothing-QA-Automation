from selenium.webdriver.common.by import By

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_logout(driver):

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
        EC.visibility_of_element_located(
            (By.ID, "logout-btn")
        )
    )

    driver.find_element(
        By.ID,
        "logout-btn"
    ).click()

    WebDriverWait(driver, 10).until(
        EC.url_to_be(
            "http://127.0.0.1:5000/"
        )
    )

    assert driver.current_url == "http://127.0.0.1:5000/"