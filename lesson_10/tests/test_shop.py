# test_shop.py ДО изменений
import allure
import pytest
from selenium import webdriver
from pages.page_shop import ShopPage

URL = "https://www.saucedemo.com/"
TOTAL = "$58.29"


@pytest.fixture()
def driver():
    """Фикстура для инициализации и закрытия драйвера Firefox."""
    driver = webdriver.Firefox()
    yield driver
    driver.quit()


@allure.title("Тест сквозной покупки товаров в SauceDemo")
@allure.description("Проверка полного цикла: авторизация,"
                    "добавление товаров в корзину,"
                    "заполнение данных клиента и проверка итоговой суммы.")
@allure.feature("Функционал интернет-магазина")
@allure.label("owner", "Илья Трофимов, группа QA 143.2")
@allure.severity(allure.severity_level.CRITICAL)
def test_shop(driver):
    """
    Основной тестовый сценарий для магазина.

    :param driver: Фикстура веб-драйвера (webdriver.Firefox).
    """
    page = ShopPage(driver, URL)

    with allure.step(f"""Авторизация на '{URL}', добавляем три
                      товара в корзину и переходим к оформлению"""):
        (page
         .login_page()
         .purchase_list()
         .new_form_purchase()
         .client_form())
    with allure.step("Получаем текст итоговой суммы заказа"):
        total_cost = page.get_total()

    with allure.step(f"Проверяем, что итоговая сумма содержит '{TOTAL}'"):
        assert TOTAL in total_cost, f"Cумма{TOTAL}, не совпадает:{total_cost}"
