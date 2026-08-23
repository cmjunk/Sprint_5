from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions
from locators import RegisterPageLocators
from locators import MainPageLocators
from locators import LoginPageLocators
from data import TestUser
from urls import Links

class TestSignIn:
    def test_signin_from_main_page(self, driver):
        driver.find_element(*MainPageLocators.LOGIN_BUTTON_MAIN).click()

        driver.find_element(*RegisterPageLocators.EMAIL_INPUT).send_keys(TestUser.EMAIL)
        driver.find_element(*RegisterPageLocators.PASSWORD_INPUT).send_keys(TestUser.PASSWORD)

        driver.find_element(*RegisterPageLocators.SUBMIT_BUTTON).click()

        WebDriverWait(driver, 10).until(expected_conditions.url_to_be(Links.MAIN_URL))
        assert driver.current_url == Links.MAIN_URL

    def test_signin_from_profile(self, driver):
        driver.find_element(*MainPageLocators.PROFILE_BUTTON).click()
        driver.find_element(*RegisterPageLocators.EMAIL_INPUT).send_keys(TestUser.EMAIL)
        driver.find_element(*RegisterPageLocators.PASSWORD_INPUT).send_keys(TestUser.PASSWORD)
        driver.find_element(*RegisterPageLocators.SUBMIT_BUTTON).click()

        WebDriverWait(driver, 10).until(expected_conditions.url_to_be(Links.MAIN_URL))
        assert driver.current_url == Links.MAIN_URL

    def signin_from_registration_form(self, driver):
        driver.find_element(*MainPageLocators.PROFILE_BUTTON).click()
        driver.find_element(*RegisterPageLocators.REGISTER_LINK).click()
        driver.find_element(*RegisterPageLocators.LOGIN_BUTTON).click()

        driver.find_element(*RegisterPageLocators.EMAIL_INPUT).send_keys(TestUser.EMAIL)
        driver.find_element(*RegisterPageLocators.PASSWORD_INPUT).send_keys(TestUser.PASSWORD)
        driver.find_element(*RegisterPageLocators.SUBMIT_BUTTON).click()

        WebDriverWait(driver, 10).until(expected_conditions.url_to_be(Links.MAIN_URL))
        assert driver.current_url == Links.MAIN_URL

    def signin_from_password_recovery_form(self, driver):
        driver.find_element(*MainPageLocators.LOGIN_BUTTON_MAIN).click()
        driver.find_element(*LoginPageLocators.PASSWORD_RECOVERY).click()
        driver.find_element(*RegisterPageLocators.LOGIN_BUTTON).click()

        driver.find_element(*RegisterPageLocators.EMAIL_INPUT).send_keys(TestUser.EMAIL)
        driver.find_element(*RegisterPageLocators.PASSWORD_INPUT).send_keys(TestUser.PASSWORD)
    
        driver.find_element(*RegisterPageLocators.SUBMIT_BUTTON).click()

        WebDriverWait(driver, 10).until(expected_conditions.url_to_be(Links.MAIN_URL))
        assert driver.current_url == Links.MAIN_URL