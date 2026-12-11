# Файл page_calc.py ДО изменений

import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CalcPage:
    """
    Класс для работы с тестируемой страницей
    калькулятора с установленной задержкой.
    """

    # Локаторы элементов калькулятора
    WAIT_BOX_VAR = (By.ID, "delay")
    CLEAN_BUTTON = (By.CSS_SELECTOR, ".clear.btn.btn-outline-danger")
    BUTTON_7 = (
        By.XPATH,
        "//span[@class='btn btn-outline-primary' and text()='7']")
    BUTTON_8 = (
        By.XPATH,
        "//span[@class='btn btn-outline-primary' and text()='8']")
    BUTTON_PLUS = (
        By.XPATH,
        "//span[@class='operator btn btn-outline-success' and text()='+']")
    BUTTON_MINUS = (
        By.XPATH,
        "//span[@class='operator btn btn-outline-success' and text()='-']")
    BUTTON_MULTIPLY = (
        By.XPATH,
        "//span[@class='operator btn btn-outline-success' and text()='×']")
    BUTTON_DIVIDE = (
        By.XPATH,
        "//span[@class='operator btn btn-outline-success' and text()='÷']")
    BUTTON_EQUALS = (
        By.XPATH,
        "//span[@class='btn btn-outline-warning' and text()='=']")
    RESULT_BOX = (By.CSS_SELECTOR, ".screen")

    def __init__(self, driver, url: str) -> None:
        """
        Инициализация страницы калькулятора.

        :param driver: Экземпляр драйвера браузера (webdriver.Chrome).
        :param url: URL-адрес страницы.
        """
        self.driver = driver
        self.url = url
        self.wait = WebDriverWait(self.driver, 10)
        self.delay_time = 10
        self.one_numb = ""
        self.operator = ""
        self.two_numb = ""

    @allure.step("Открываем страницу калькулятора")
    def open_page(self) -> 'CalcPage':
        """
        Открывает страницу по URL и разворачивает окно браузера на весь экран.

        :return: Экземпляр текущего класса (CalcPage) для цепочки вызовов.
        """
        self.driver.get(self.url)
        self.driver.maximize_window()
        return self

    @allure.step("Вводим время задержки: {wait_time} секунд")
    def input_number_wait(self, wait_time: int) -> 'CalcPage':
        """
        Вводит значение задержки в поле ввода и сохраняет его.

        :param wait_time: Время задержки в секундах (int).
        :return: Экземпляр текущего класса (CalcPage) для цепочки вызовов.
        """
        input_field = self.wait.until(
            EC.element_to_be_clickable(
                self.WAIT_BOX_VAR))
        input_field.clear()
        input_field.send_keys(str(wait_time))
        self.delay_time = int(wait_time)
        return self

    @allure.step("Выполняется вычисление 7 + 8")
    def result_calculation(self) -> 'CalcPage':
        """
        Очищает экран калькулятора и выполняет вычисление 7 + 8.

        :return: Экземпляр текущего класса (CalcPage) для цепочки вызовов.
        :rtype: CalcPage
        """
        self.wait.until(EC.element_to_be_clickable(self.CLEAN_BUTTON)).click()

        self.one_numb = "7"
        self.wait.until(EC.element_to_be_clickable(self.BUTTON_7)).click()

        self.operator = "+"
        self.wait.until(EC.element_to_be_clickable(self.BUTTON_PLUS)).click()

        self.two_numb = "8"
        self.wait.until(EC.element_to_be_clickable(self.BUTTON_8)).click()

        self.wait.until(EC.element_to_be_clickable(self.BUTTON_EQUALS)).click()
        return self

    @property
    def text_numb_sum(self) -> str:
        """
        Формируется строка текущего выражения для проверки.

        :return: Строка вида "7+8".
        """
        return f"{self.one_numb}{self.operator}{self.two_numb}"

    @allure.step("Ожидаем завершения вычисления, "
                 "ожидаемый результат: {result}")
    def assert_calculation(self, result) -> str:
        """
        Ожидает завершения вычисления согласно
        установленному времени и возвращает результат.

        param result: Ожидаемое число для контекста.
        return: Текст результата из поля вывода.
        """
        WebDriverWait(
            self.driver,
            self.delay_time +
            5).until_not(
            EC.text_to_be_present_in_element(
                self.RESULT_BOX,
                self.text_numb_sum))

        result_element = self.driver.find_element(*self.RESULT_BOX)
        return result_element.text.strip()
