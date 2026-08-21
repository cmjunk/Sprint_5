from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions

def test_signin_from_main_page(driver):
    driver.find_element(By.XPATH, "//button[text()='Войти в аккаунт']").click()

    driver.find_element(By.XPATH, "//div[label[text()='Email']]/input").send_keys('Maria_Sintsova_47@yandex.ru')
    driver.find_element(By.CSS_SELECTOR, "input[type='password']").send_keys('12345678')

    driver.find_element(By.XPATH, "//button[text()='Войти']").click()

    WebDriverWait(driver, 10).until(expected_conditions.url_to_be("https://stellarburgers.education-services.ru/"))
    assert driver.current_url == 'https://stellarburgers.education-services.ru/'

def test_signin_from_profile(driver):
    driver.find_element(By.CSS_SELECTOR, "a[href='/account']").click()
    driver.find_element(By.XPATH, "//div[label[text()='Email']]/input").send_keys('Maria_Sintsova_47@yandex.ru')

    driver.find_element(By.CSS_SELECTOR, "input[type='password']").send_keys('12345678')
    driver.find_element(By.XPATH, "//button[text()='Войти']").click()

    WebDriverWait(driver, 10).until(expected_conditions.url_to_be("https://stellarburgers.education-services.ru/"))
    assert driver.current_url == 'https://stellarburgers.education-services.ru/'

def signin_from_registration_form(driver):
    driver.find_element(By.CSS_SELECTOR, "a[href='/account']").click()
    driver.find_element(By.CSS_SELECTOR, "a[href='/register']").click()
    driver.find_element(By.CSS_SELECTOR, "a[href='/login']").click()

    driver.find_element(By.XPATH, "//div[label[text()='Email']]/input").send_keys('Maria_Sintsova_47@yandex.ru')
    driver.find_element(By.CSS_SELECTOR, "input[type='password']").send_keys('12345678')
    driver.find_element(By.XPATH, "//button[text()='Войти']").click()

    WebDriverWait(driver, 10).until(expected_conditions.url_to_be("https://stellarburgers.education-services.ru/"))
    assert driver.current_url == 'https://stellarburgers.education-services.ru/'

def signin_from_password_recovery_form(driver):
    driver.find_element(By.XPATH, "//button[text()='Войти в аккаунт']").click()
    driver.find_element(By.CSS_SELECTOR, "a[href='/forgot-password']").click()
    driver.find_element(By.CSS_SELECTOR, "a[href='/login']").click()

    driver.find_element(By.XPATH, "//div[label[text()='Email']]/input").send_keys('Maria_Sintsova_47@yandex.ru')
    driver.find_element(By.CSS_SELECTOR, "input[type='password']").send_keys('12345678')
    
    driver.find_element(By.XPATH, "//button[text()='Войти']").click()

    WebDriverWait(driver, 10).until(expected_conditions.url_to_be("https://stellarburgers.education-services.ru/"))
    assert driver.current_url == 'https://stellarburgers.education-services.ru/'    