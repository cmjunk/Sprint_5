import pytest
from selenium import webdriver


@pytest.fixture
def driver():
    chrome_driver = webdriver.Chrome()
    chrome_driver.get("https://stellarburgers.education-services.ru/")
    yield chrome_driver
    chrome_driver.quit()