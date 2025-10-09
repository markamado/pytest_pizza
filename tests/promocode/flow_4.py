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
@allure.story("Проверка ввести промокод дважды")
class TestPromo:

    @allure.title("Регистрация")
    def test_reg(self, selenium):

        #Для начала теста нужно ввести тестовые имя(62) и почту(63) в соответветсвующие строки

        """
        Шаги:
            1. Нажать кнопку "Мой Аккаунт"
            2. Нажать кнопку "Зарегистрироваться"
            3. В поле "Имя пользователя" ввести валидные значения (Имя)
            4. В поле "Адрес почты" ввести валидные значения (e-mail)
            5. В поле "Пароль" ввести валидные значения (Пароль)
            6. Нажать кнопку "Зарегистрироваться"
            7. Перейти на главную страничку
            8. Добавить товар в корзину
            9. Перейти в корзину
            10. Ввести промокод
            11. Нажать кнопку "Применить купон"
            12. Нажать кнопку "Перейти к оплате"
            13. Заполнить детали заказа
            14. Выбрать дату
            15. Выбрать оплату при доставке
            16. Согласиться с условиями
            17.Нажать на кнопку "Оформить заказ"
            18. Перейти на главную страничку
            19. Добавить товар в корзину
            20. Перейти в корзину
            21. Ввести промокод
            22. Нажать кнопку "Применить купон"

            Ожидаемый результат: КУпон повторно не активируется
        """
        selenium.get("https://pizzeria.skillbox.cc/")
        selenium.find_element(By.CSS_SELECTOR, '#menu-item-30 > a').click()
        wait=WebDriverWait(selenium, 5)
        wait.until(EC.url_contains("https://pizzeria.skillbox.cc/my-account/"))
        selenium.find_element(By.CSS_SELECTOR, 'form > p:nth-child(5) > button').click()
        WebDriverWait(selenium, 5).until(
            EC.url_contains("https://pizzeria.skillbox.cc/register/")
        )
        selenium.find_element(By.XPATH, "//*[@id='reg_username']").send_keys("mark 7")
        selenium.find_element(By.XPATH, '//*[@id="reg_email"]').send_keys("Martl@mail.ru")
        selenium.find_element(By.XPATH, '//*[@id="reg_password"]').send_keys("qwerty")
        selenium.find_element(By.CSS_SELECTOR, 'p.woocommerce-FormRow.form-row > button').click()
        print(f'Новый пользователь успешно зарегистрирован')
        time.sleep(2)

        selenium.find_element(By.CSS_SELECTOR,'#menu-item-26 > a').click()
        el1 = selenium.find_element(By.XPATH, '//*[@id="accesspress_store_product-5"]/ul/div/div/li[5]/div/a[1]')
        action_chains = ActionChains(selenium)
        action_chains.move_to_element(el1).perform()
        selenium.find_element(By.XPATH,
                            '//*[@id="accesspress_store_product-5"]/ul/div/div/li[5]/div/a[2]').click()
        selenium.find_element(By.CSS_SELECTOR, "#menu-item-29 > a").click()

        wait = WebDriverWait(selenium, 10)
        wait.until(EC.url_contains("https://pizzeria.skillbox.cc/cart/"))
        original_price = selenium.find_element(By.XPATH,
                                             "//tr[@class='cart-subtotal']//span[@class='woocommerce-Price-amount amount']/bdi")
        original_total = extract_price(original_price.text)
        selenium.find_element(By.CSS_SELECTOR, "#coupon_code").send_keys("GIVEMEHALYAVA")
        selenium.find_element(By.CSS_SELECTOR, "td > div > button").click()
        print(f'Промокод активирован')

        selenium.find_element(By.CSS_SELECTOR,
                              '#post-20 > div > div > div > div.woocommerce > div.cart-collaterals > div > div > a').click()
        wait = WebDriverWait(selenium, 10)
        time.sleep(2)

        selenium.find_element(By.XPATH,
                              '//*[@id="billing_first_name"]').send_keys("Mark")
        selenium.find_element(By.XPATH,
                              '//*[@id="billing_last_name"]').send_keys("Balde")
        selenium.find_element(By.XPATH,
                              '//*[@id="billing_address_1"]').send_keys("Ямская 5. д5")
        selenium.find_element(By.XPATH,
                              '//*[@id="billing_city"]').send_keys("Москва")
        selenium.find_element(By.XPATH,
                              '//*[@id="billing_state"]').send_keys("Московская")
        selenium.find_element(By.XPATH,
                              '//*[@id="billing_postcode"]').send_keys("123456")
        selenium.find_element(By.XPATH,
                              '//*[@id="billing_phone"]').send_keys("79992225577")
        selenium.find_element(By.XPATH,
                              '//*[@id="order_date"]').send_keys("10102025")
        selenium.find_element(By.XPATH,
                              '//*[@id="payment_method_cod"]').click()
        selenium.find_element(By.XPATH,
                              '//*[@id="terms"]').click()
        selenium.find_element(By.XPATH,
                              '//*[@id="place_order"]').click()
        print(f'Заказ оформлен!')

        time.sleep(3)
        selenium.find_element(By.CSS_SELECTOR, '#menu-item-26 > a').click()
        el1 = selenium.find_element(By.XPATH, '//*[@id="accesspress_store_product-5"]/ul/div/div/li[5]/div/a[1]')
        action_chains = ActionChains(selenium)
        action_chains.move_to_element(el1).perform()
        selenium.find_element(By.XPATH,
                              '//*[@id="accesspress_store_product-5"]/ul/div/div/li[5]/div/a[2]').click()
        selenium.find_element(By.CSS_SELECTOR, "#menu-item-29 > a").click()

        wait = WebDriverWait(selenium, 10)
        wait.until(EC.url_contains("https://pizzeria.skillbox.cc/cart/"))
        original_price = selenium.find_element(By.XPATH,
                                               "//tr[@class='cart-subtotal']//span[@class='woocommerce-Price-amount amount']/bdi")
        original_total = extract_price(original_price.text)
        selenium.find_element(By.CSS_SELECTOR, "#coupon_code").send_keys("GIVEMEHALYAVA")
        selenium.find_element(By.CSS_SELECTOR, "td > div > button").click()

        WebDriverWait(selenium, 5).until(EC.text_to_be_present_in_element(
            (By.CSS_SELECTOR, "div.woocommerce-notices-wrapper > div"),
            "Coupon code applied successfully."
        ))
        discounted_price = selenium.find_element(By.XPATH,
                                               '//*[@id="post-20"]/div/div/div/div[2]/div[2]/div/table/tbody/tr[3]/td/strong/span/bdi')
        discounted_total = extract_price(discounted_price.text)

        expected_total = original_total * 0.9
        tolerance = 0.01

        if abs(discounted_total - expected_total) < tolerance:
            print(f"Ошибка: Промокод активирован!")
            return True
        else:
            print(f"Второй раз промокод не сработал")
            return False
