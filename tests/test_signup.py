from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions
from tests.generators import generate_login 
from tests.generators import generate_password 

def test_signup_with_valid_login_password(driver):
    driver.find_element(By.XPATH, "//button[text()='Войти в аккаунт']").click()
    driver.find_element(By.CSS_SELECTOR, "a[href='/register']").click()

    driver.find_element(By.XPATH, "//div[label[text()='Имя']]/input").send_keys('Имя')
    driver.find_element(By.XPATH, "//div[label[text()='Email']]/input").send_keys(generate_login())
    driver.find_element(By.CSS_SELECTOR, "input[type='password']").send_keys(generate_password())
    driver.find_element(By.XPATH, "//button[text()='Зарегистрироваться']").click()

    WebDriverWait(driver, 10).until(expected_conditions.url_to_be("https://stellarburgers.education-services.ru/login"))
    assert driver.current_url == 'https://stellarburgers.education-services.ru/login'

def test_signup_with_invalid_password(driver):
    driver.find_element(By.XPATH, "//button[text()='Войти в аккаунт']").click()
    driver.find_element(By.CSS_SELECTOR, "a[href='/register']").click()

    driver.find_element(By.XPATH, "//div[label[text()='Имя']]/input").send_keys('Имя')
    driver.find_element(By.XPATH, "//div[label[text()='Email']]/input").send_keys(generate_login())
    driver.find_element(By.CSS_SELECTOR, "input[type='password']").send_keys('123')
    driver.find_element(By.XPATH, "//button[text()='Зарегистрироваться']").click()

    error = WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located((By.CSS_SELECTOR, "p.input__error")))
    assert error.text == 'Некорректный пароль'

