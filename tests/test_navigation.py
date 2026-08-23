from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions
from locators import MainPageLocators
from locators import RegisterPageLocators
from locators import AccountPageLocators
from data import TestUser
from urls import Links

class TestNavigation:
    def _login(self, driver):
        driver.find_element(*MainPageLocators.LOGIN_BUTTON_MAIN).click()
        driver.find_element(*RegisterPageLocators.EMAIL_INPUT).send_keys(TestUser.EMAIL)
        driver.find_element(*RegisterPageLocators.PASSWORD_INPUT).send_keys(TestUser.Password)
        driver.find_element(*RegisterPageLocators.SUBMIT_BUTTON).click()
        WebDriverWait(driver, 10).until(expected_conditions.url_to_be(Links.MAIN_URL))

    def test_profile_click_takes_to_profile(self, driver):
        self._login(driver)
        driver.find_element(*MainPageLocators.PROFILE_BUTTON).click()

        WebDriverWait(driver, 10).until(expected_conditions.url_to_be(Links.ACCOUNT_URL))
        assert driver.current_url == Links.LOGIN_URL

    def test_constructor_click_takes_to_main_page(self, driver):
        self._login(driver)
        driver.find_element(*MainPageLocators.PROFILE_BUTTON).click()
        driver.find_element(*MainPageLocators.CONSTRUCTOR_BUTTON).click()

        assert driver.current_url == Links.MAIN_URL

    def test_logo_click_takes_to_constructor(self, driver):
        self._login(driver)
        driver.find_element(*MainPageLocators.PROFILE_BUTTON).click()
        driver.find_element(*MainPageLocators.LOGO_LINK).click()

        assert driver.current_url == Links.MAIN_URL

    def test_logout_click_takes_to_signin_page(self, driver):
        self._login(driver)
        driver.find_element(*MainPageLocators.PROFILE_BUTTON).click()

        WebDriverWait(driver, 10).until(expected_conditions.element_to_be_clickable(*AccountPageLocators.LOGOUT_BUTTON))
        driver.find_element(*AccountPageLocators.LOGOUT_BUTTON).click()

        WebDriverWait(driver, 10).until(expected_conditions.url_to_be(Links.LOGIN_URL))
        assert driver.current_url == Links.LOGIN_URL


