import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By


@pytest.fixture
def driver():
    options = Options()
    options.add_argument("--headless")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    driver = webdriver.Chrome(options=options)
    driver.implicitly_wait(10)
    yield driver
    driver.quit()


def test_successful_login(driver):
    driver.get("https://the-internet.herokuapp.com/login")
    username_field = driver.find_element(By.ID, "username")
    password_field = driver.find_element(By.ID, "password")

    username_field.send_keys("tomsmith")
    password_field.send_keys("SuperSecretPassword!")

    login_button = driver.find_element(By.CSS_SELECTOR, ".fa.fa-2x.fa-sign-in")
    login_button.click()

    success_message = driver.find_element(By.CLASS_NAME, "flash.success").text
    assert "You logged into a secure area!" in success_message


def test_unsuccessful_login(driver):
    driver.get("https://the-internet.herokuapp.com/login")
    username_field = driver.find_element(By.ID, "username")
    password_field = driver.find_element(By.ID, "password")


    username_field.send_keys("tomsmit")
    password_field.send_keys("SuperSecretPassword")

    login_button = driver.find_element(By.CSS_SELECTOR, ".fa.fa-2x.fa-sign-in")
    login_button.click()

    error_message = driver.find_element(By.CLASS_NAME, "flash.error").text
    assert "Your username is invalid!" in error_message or \
           "Your password is invalid!" in error_message