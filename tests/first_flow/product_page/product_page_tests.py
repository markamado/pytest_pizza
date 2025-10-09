
import allure
import pytest
import time
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.wait import WebDriverWait
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support import expected_conditions as EC


@pytest.fixture(scope="function")
def selenium():
    """Фикстура для инициализации браузера"""
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")
    options.add_argument("--disable-notifications")

    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=options
    )
    driver.implicitly_wait(10)
    driver.get("https://pizzeria.skillbox.cc/")

    yield driver

    driver.quit()


@allure.feature("Full Accounts")
@allure.story("Waiting")
class TestPizzeria:

    @allure.title("Добавление десерта 'Морковный каприз' в корзину")
    def test_filter_slider(self, selenium): #done
        """
        Шаги:
        1. На слайдере фильтрации цены поставить максимальное значение 140р
        2. Нажать на кнопку "Применить"
        3. Нажать кнопку "В корзину"
        Ожидаемый результат: Товар добавляется в корзину
        """

        selenium.get("https://pizzeria.skillbox.cc/product-category/menu/deserts/?min_price=110&max_price=190")
        right_filter_slider = selenium.find_element(By.CSS_SELECTOR,
                                                    'span.ui-slider-handle.ui-corner-all.ui-state-default:nth-child(3)')
        action_chains = ActionChains(selenium)
        action_chains.click_and_hold(right_filter_slider).move_by_offset(-200, 0).release().perform()
        apply_button = selenium.find_element(By.CSS_SELECTOR, 'div.price_slider_amount > button')
        apply_button.click()
        time.sleep(2)
        add_to_cart_button = selenium.find_element(By.XPATH,
                                                   '//*[@id="primary"]/div/div[3]/ul/li[2]/div[2]/div/a')
        add_to_cart_button.click()

    @allure.title("Переход в корзину из карточки товара")
    def test_go_to_cart(self, selenium): #done
        """
        Шаги:
        1. Нажать на кнопку "Корзина" в меню сайта
        Ожидаемый результат: Открывается страница "Корзины". В ней видны количество заранее добавленных пицц
        """
        selenium.get("https://pizzeria.skillbox.cc/product-category/menu/deserts/?min_price=110&max_price=190")
        right_filter_slider = selenium.find_element(By.CSS_SELECTOR,
                                                    'span.ui-slider-handle.ui-corner-all.ui-state-default:nth-child(3)')
        action_chains = ActionChains(selenium)
        action_chains.click_and_hold(right_filter_slider).move_by_offset(-200, 0).release().perform()
        apply_button = selenium.find_element(By.CSS_SELECTOR, 'div.price_slider_amount > button')
        apply_button.click()
        time.sleep(2)
        cake_button = selenium.find_element(By.XPATH,
                                                   '//*[@id="primary"]/div/div[3]/ul/li[2]/div[1]/div/div/div/a')
        cake_button.click()
        wait_cake = WebDriverWait(selenium, 10)
        wait_cake.until(EC.url_contains("https://pizzeria.skillbox.cc/product/%d0%b4%d0%b5%d1%81%d0%b5%d1%80%d1%82-%d0%bc%d0%be%d1%80%d0%ba%d0%be%d0%b2%d0%bd%d1%8b%d0%b9-%d0%ba%d0%b0%d0%bf%d1%80%d0%b8%d0%b7/"))
        selenium.find_element(By.XPATH,'//*[@id="product-433"]/div[2]/form/button').click()
        selenium.find_element(By.XPATH,'//*[@id="menu-item-29"]/a').click()
        wait = WebDriverWait(selenium, 10)
        wait.until(EC.url_contains("https://pizzeria.skillbox.cc/cart/"))

        # Проверяем, что мы на странице корзины
        assert "cart" in selenium.current_url.lower() or "корзина" in selenium.page_source.lower()

        # Проверяем наличие добавленных товаров
        cart_items = selenium.find_elements(By.CSS_SELECTOR, '.cart_item')
        assert len(cart_items) > 0, "В корзине нет товаров"