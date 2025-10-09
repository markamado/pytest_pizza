import re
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

def extract_price(price_text):
    """Функция для извлечения числового значения из строки с ценой"""
    cleaned_text = re.sub(r'[^\d,.]', '', price_text)
    cleaned_text = cleaned_text.replace(',', '.')
    return float(cleaned_text)

@allure.feature("Full Accounts")
@allure.story("Waiting")

class Test:

    @allure.title("Проверка промокода GIVEMEHALYAVA")
    def test_GIVEMEHALYAVA(self, selenium): #done
        """
            Шаги:
            1. Открыть главную страницу
            2. Добавить товар в корзину
            3. Нажать на кнопку "Корзина"
            4. В поле промокода ввести "GIVEMEHALYAVA"
            5. Нажать на кнопку "Применить купон"
            Ожидаемый результат: Цена снизиться на 10%
        """
        driver = selenium
        driver.get("https://pizzeria.skillbox.cc/")
        el1 = driver.find_element(By.XPATH, '//*[@id="accesspress_store_product-5"]/ul/div/div/li[5]/div/a[1]')
        action_chains = ActionChains(driver)
        action_chains.move_to_element(el1).perform()
        driver.find_element(By.XPATH,
                            '//*[@id="accesspress_store_product-5"]/ul/div/div/li[5]/div/a[2]').click()
        driver.find_element(By.CSS_SELECTOR, "#menu-item-29 > a").click()

        wait = WebDriverWait(driver, 10)
        wait.until(EC.url_contains("https://pizzeria.skillbox.cc/cart/"))
        original_price = driver.find_element(By.XPATH,
                                             "//tr[@class='cart-subtotal']//span[@class='woocommerce-Price-amount amount']/bdi")
        original_total = extract_price(original_price.text)
        driver.find_element(By.CSS_SELECTOR, "#coupon_code").send_keys("GIVEMEHALYAVA")
        driver.find_element(By.CSS_SELECTOR, "td > div > button").click()

        WebDriverWait(driver, 5).until(EC.text_to_be_present_in_element(
            (By.CSS_SELECTOR, "div.woocommerce-notices-wrapper > div"),
            "Coupon code applied successfully."
        ))

        discounted_price = driver.find_element(By.XPATH,
                                               '//*[@id="post-20"]/div/div/div/div[2]/div[2]/div/table/tbody/tr[3]/td/strong/span/bdi')
        discounted_total = extract_price(discounted_price.text)

        expected_total = original_total * 0.9
        tolerance = 0.01

        if abs(discounted_total - expected_total) < tolerance:
            print(f"Промокод сработал")
            return True
        else:
            print(f"Скидка не сработала: ожидалось {expected_total}, получено {discounted_total}")
            return False