from selenium.webdriver.common.by import By
from locators import MainPageLocators

class TestConstructor:
    def test_buns_click_takes_to_buns_tab(self, driver):
        driver.find_element(*MainPageLocators.SAUCES_TAB).click()
        driver.find_element(*MainPageLocators.BUNS_TAB).click()

        buns_tab = driver.find_element(By.XPATH, "//span[text()='Булки']/parent::div")
        assert "tab_tab_type_current" in buns_tab.get_attribute("class")

    def test_sauces_click_takes_to_sauces_tab(self, driver):
        driver.find_element(*MainPageLocators.SAUCES_TAB).click()

        sauces_tab = driver.find_element(By.XPATH, "//span[text()='Соусы']/parent::div")
        assert "tab_tab_type_current" in sauces_tab.get_attribute("class")

    def test_fillings_click_takes_to_fillings_tab(self, driver):
        driver.find_element(*MainPageLocators.FILLINGS_TAB).click()

        fillings_tab = driver.find_element(By.XPATH, "//span[text()='Начинки']/parent::div")
        assert "tab_tab_type_current" in fillings_tab.get_attribute("class")
