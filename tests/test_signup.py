from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions
from generators import generate_login 
from generators import generate_password 
from locators import MainPageLocators
from locators import RegisterPageLocators
from urls import Links

class TestSignup:
    def test_signup_with_valid_login_password(self, driver):
        driver.find_element(*MainPageLocators.LOGIN_BUTTON).click()
        driver.find_element(*RegisterPageLocators.REGISTER_LINK).click()

        driver.find_element(*RegisterPageLocators.NAME_INPUT).send_keys('Имя')
        driver.find_element(*RegisterPageLocators.EMAIL_INPUT).send_keys(generate_login())
        driver.find_element(*RegisterPageLocators. PASSWORD_INPUT).send_keys(generate_password())
        driver.find_element(*RegisterPageLocators. REGISTER_FINAL).click()

        WebDriverWait(driver, 10).until(expected_conditions.url_to_be(Links.LOGIN_URL))
        assert driver.current_url == Links.LOGIN_URL

    def test_signup_with_invalid_password(driver):
        driver.find_element(*MainPageLocators.LOGIN_BUTTON_MAIN).click()
        driver.find_element(*RegisterPageLocators.REGISTER_LINK).click()

        driver.find_element(*RegisterPageLocators.NAME_INPUT).send_keys('Имя')
        driver.find_element(*RegisterPageLocators.EMAIL_INPUT).send_keys(generate_login())
        driver.find_element(*RegisterPageLocators.PASSWORD_INPUT).send_keys('123')
        driver.find_element(*RegisterPageLocators.REGISTER_FINAL).click()

        error = WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(*RegisterPageLocators.PASSWORD_ERROR))
        assert error.text == 'Некорректный пароль'

