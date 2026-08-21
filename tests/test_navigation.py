from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions

def _login(driver):
    driver.find_element(By.CSS_SELECTOR, "a[href='/account']").click()
    driver.find_element(By.XPATH, "//div[label[text()='Email']]/input").send_keys('Maria_Sintsova_47@yandex.ru')
    driver.find_element(By.CSS_SELECTOR, "input[type='password']").send_keys('12345678')
    driver.find_element(By.XPATH, "//button[text()='Войти']").click()
    WebDriverWait(driver, 10).until(expected_conditions.url_to_be('https://stellarburgers.education-services.ru/'))

def test_profile_click_takes_to_profile(driver):
    _login(driver)
    driver.find_element(By.CSS_SELECTOR, "a[href='/account']").click()

    WebDriverWait(driver, 10).until(expected_conditions.url_to_be('https://stellarburgers.education-services.ru/account'))
    assert driver.current_url == 'https://stellarburgers.education-services.ru/login'

def test_constructor_click_takes_to_main_page(driver):
    _login(driver)
    driver.find_element(By.CSS_SELECTOR, "a[href='/account']").click()
    driver.find_element(By.XPATH, "//p[text()='Конструктор']").click()

    assert driver.current_url == 'https://stellarburgers.education-services.ru/'

def test_logo_click_takes_to_constructor(driver):
    _login(driver)
    driver.find_element(By.CSS_SELECTOR, "a[href='/account']").click()
    driver.find_element(By.CSS_SELECTOR, "[class^='AppHeader_header__logo'] a").click()

    assert driver.current_url == 'https://stellarburgers.education-services.ru/'

def test_logout_click_takes_to_signin_page(driver):
    _login(driver)
    driver.find_element(By.CSS_SELECTOR, "a[href='/account']").click()

    WebDriverWait(driver, 10).until(expected_conditions.element_to_be_clickable((By.XPATH, "//button[text()='Выход']")))
    driver.find_element(By.XPATH, "//button[text()='Выход']").click()

    WebDriverWait(driver, 10).until(expected_conditions.url_to_be('https://stellarburgers.education-services.ru/login'))
    assert driver.current_url == 'https://stellarburgers.education-services.ru/login'


