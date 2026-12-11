# test_calc.py ДО изменений
import allure
import pytest
from selenium import webdriver
from pages.page_calc import CalcPage

URL = "https://bonigarcia.dev/selenium-webdriver-java/slow-calculator.html"
WAIT_TIME_VAR = 5
NUMBER_TEST = 15
NUMBER_TEST_CONTR = 15


@pytest.fixture()
def driver():
    """Фикстура для инициализации и закрытия драйвера Chrome."""

    driver = webdriver.Chrome()
    yield driver
    driver.quit()


@allure.title("Тест калькулятора с искусственной задержкой")
@allure.description("Проверка корректности работы калькулятора,"
                    "который отвечает с задержкой."
                    "Выполняется вычисление 7+8.")
@allure.feature("Функционал калькулятора")
@allure.label("owner", "Илья Трофимов, группа QA 143.2")
@allure.severity(allure.severity_level.CRITICAL)
def test_calc(driver):
    """
    Основной тестовый сценарий для калькулятора.

    :param driver: Фикстура веб-драйвера (webdriver.Chrome).
    """
    page = CalcPage(driver, URL)

    with allure.step(f"""Открываем страницу '{URL}',
                     задаём задержку {WAIT_TIME_VAR} сек
                     и производим вычисление 7+8"""):

        (page
         .open_page()
         .input_number_wait(WAIT_TIME_VAR)
         .result_calculation())

    with allure.step("Получаем фактический результат из поля вывода"):
        fact_result = page.assert_calculation(NUMBER_TEST)

        print(
            f"Результат {
                'совпадает' if fact_result == str(NUMBER_TEST)
                else 'не совпадает'}")

    with allure.step(f"Проверяем (assert), что результат равен {NUMBER_TEST}"):
        assert fact_result == str(NUMBER_TEST), (
            f"результат не '{NUMBER_TEST}', а '{fact_result}'"
        )
