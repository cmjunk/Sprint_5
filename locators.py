from selenium.webdriver.common.by import By

class RegisterPageLocators:
    NAME_INPUT = (By.XPATH, "//div[label[text()='Имя']]/input") # Поле "Имя"
    PASSWORD_INPUT = (By.CSS_SELECTOR, "input[type='password']")  # Поле «Пароль» 
    EMAIL_INPUT = (By.XPATH, "//div[label[text()='Email']]/input")  # Поле «Email» 
    REGISTER_LINK = (By.CSS_SELECTOR, "a[href='/register']") # Кнопка "Зарегистрироваться" на странице входа
    SUBMIT_BUTTON = (By.XPATH, "//button[text()='Войти']") # Кнопка "Войти"
    REGISTER_FINAL=(By.XPATH, "//button[text()='Зарегистрироваться']") # Кнопка "Зарегистрироваться" после ввода данных
    PASSWORD_ERROR=(By.XPATH, "//div[p][text()='Некорректный пароль']]/p") # Ошибка "Некорректный пароль"
    LOGIN_BUTTON = (By.CSS_SELECTOR, "a[href='/login']") # Кнопка в строке "Уже зарегистрированы?"


class MainPageLocators:
    LOGIN_BUTTON_MAIN = (By.XPATH, "//button[text()='Войти в аккаунт']") # Кнопка «Войти в аккаунт»
    PROFILE_BUTTON = (By.CSS_SELECTOR, "a[href='/account']") # Кнопка «Личный кабинет»
    LOGO_LINK = (By.CSS_SELECTOR, "[class^='AppHeader_header__logo'] a") # Логотип Stellar Burgers 
    CONSTRUCTOR_BUTTON = (By.XPATH, "//p[text()='Конструктор']") # Кнопка "Конструктор"
    BUNS_TAB = (By.XPATH, "//span[text()='Булки']") # Вкладка "Булка"
    SAUCES_TAB = (By.XPATH, "//span[text()='Соусы']") # Вкладка "Соусы"
    FILLINGS_TAB = (By.XPATH, "//span[text()='Начинки']") # Вкладка "Начинки"

class LoginPageLocators:
    PASSWORD_RECOVERY_BUTTON = (By.CSS_SELECTOR, "a[href='/forgot-password']") # Кнопка Восстановить пароль

class AccountPageLocators:
    LOGOUT_BUTTON = (By.XPATH, "//button[text()='Выход']") # Кнопка "Выход"     