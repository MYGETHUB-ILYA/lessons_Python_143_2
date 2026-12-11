# Файл page_shop.py ДО изменений
import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import faker

fake = faker.Faker('ru_RU')
WAIT_TIME = 10


class ShopPage:
    """
    Класс для взаимодействия со страницей интернет-магазина SauceDemo.
    """

    LOGIN_USER = "standard_user"
    PASSWORD_USER = "secret_sauce"

    # Локаторы для FireFox
    LOGIN_USER_LOCATOR = (By.CSS_SELECTOR, "[data-test='username']")
    PASSWORD_USER_LOCATOR = (By.CSS_SELECTOR, "[data-test='password']")
    BUTTON_LOGIN_LOCATOR = (By.ID, "login-button")
    FIRST_NAME_LOCATOR = (By.ID, "first-name")
    LAST_NAME_LOCATOR = (By.ID, "last-name")
    ZIP_CODE_LOCATOR = (By.ID, "postal-code")
    CONTINUE_LOCATOR = (By.ID, "continue")
    PRODUCT_1_LOCATOR = (By.ID, "add-to-cart-sauce-labs-backpack")
    PRODUCT_2_LOCATOR = (By.ID, "add-to-cart-sauce-labs-bolt-t-shirt")
    PRODUCT_3_LOCATOR = (By.ID, "add-to-cart-sauce-labs-onesie")
    CART_CONTAINER_LOCATOR = (By.ID, "shopping_cart_container")
    CHECKOUT_LOCATOR = (By.ID, "checkout")
    TOTAL_LABEL_LOCATOR = (By.CSS_SELECTOR, "[data-test='total-label']")

    def __init__(self, driver, url: str) -> None:
        """
        Инициализация страницы магазина.

        :param driver: Экземпляр драйвера браузера (webdriver.Firefox).
        :param url: URL-адрес страницы (str).
        """

        self.driver = driver
        self.url = url
        self.wait = WebDriverWait(self.driver, WAIT_TIME)

    @allure.step("Авторизация в системе")
    def login_page(self) -> 'ShopPage':
        """
        Открывает страницу, вводит логин/пароль и нажимает кнопку входа.

        :return: Экземпляр текущего класса (ShopPage) для цепочки вызовов.
        """

        self.driver.get(self.url)
        self.driver.maximize_window()

        user_field = self.wait.until(
            EC.element_to_be_clickable(
                self.LOGIN_USER_LOCATOR))
        user_field.clear()
        user_field.send_keys(self.LOGIN_USER)

        password_field = self.wait.until(
            EC.element_to_be_clickable(
                self.PASSWORD_USER_LOCATOR))
        password_field.clear()
        password_field.send_keys(self.PASSWORD_USER)

        self.wait.until(
            EC.element_to_be_clickable(
                self.BUTTON_LOGIN_LOCATOR)).click()
        return self

    @allure.step("Добавляем 3 товара в корзину")
    def purchase_list(self) -> 'ShopPage':
        """
        Добавляет три товара (Backpack, Bolt T-Shirt, Onesie) в корзину.

        :return: Экземпляр текущего класса (ShopPage) для цепочки вызовов.
        :rtype: ShopPage
        """
        self.wait.until(
            EC.element_to_be_clickable(
                self.PRODUCT_1_LOCATOR)).click()
        self.wait.until(
            EC.element_to_be_clickable(
                self.PRODUCT_2_LOCATOR)).click()
        self.wait.until(
            EC.element_to_be_clickable(
                self.PRODUCT_3_LOCATOR)).click()
        return self

    @allure.step("Переходим в корзину и нажимаем Checkout")
    def new_form_purchase(self) -> 'ShopPage':
        """
        Открывает корзину и инициирует процесс оформления заказа.

        :return: Экземпляр текущего класса (ShopPage) для цепочки вызовов.
        :rtype: ShopPage
        """
        self.wait.until(
            EC.element_to_be_clickable(
                self.CART_CONTAINER_LOCATOR)).click()
        self.wait.until(
            EC.element_to_be_clickable(
                self.CHECKOUT_LOCATOR)).click()
        return self

    @allure.step("Заполняем форму клиента случайными данными")
    def client_form(self) -> 'ShopPage':
        """
        Заполняет форму клиента случайными данными
        (имя, фамилия, почтовый индекс) и нажимает Continue.

        return: Экземпляр текущего класса (ShopPage) для цепочки вызовов.
        """
        first_name_field = self.wait.until(
            EC.element_to_be_clickable(
                self.FIRST_NAME_LOCATOR))
        first_name_field.clear()
        first_name_field.send_keys(fake.first_name())

        last_name_field = self.wait.until(
            EC.element_to_be_clickable(
                self.LAST_NAME_LOCATOR))
        last_name_field.clear()
        last_name_field.send_keys(fake.last_name())

        zip_field = self.wait.until(
            EC.element_to_be_clickable(
                self.ZIP_CODE_LOCATOR))
        zip_field.clear()
        zip_field.send_keys(fake.postcode())

        self.wait.until(
            EC.element_to_be_clickable(
                self.CONTINUE_LOCATOR)).click()
        return self

    @allure.step("Считываем итоговую сумму заказа")
    def get_total(self) -> str:
        """
        Ожидает появления элемента с итоговой суммой и возвращает его текст.

        :return: Строка с итоговой стоимостью, "Total: $58.29" (str).
        """
        return self.wait.until(
            EC.visibility_of_element_located(self.TOTAL_LABEL_LOCATOR)
        ).text
