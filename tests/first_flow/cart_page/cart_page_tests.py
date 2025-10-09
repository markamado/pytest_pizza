import allure
import pytest
import time
from selenium.webdriver import ActionChains
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.wait import WebDriverWait
from webdriver_manager.chrome import ChromeDriverManager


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

class Test:

    @allure.title("Увеличение кол-ва пицц внутри корзины")
    def test_increasing_the_number_of_product(self, selenium): #done
        """
        Шаги:
        1. Открыть главную страницу
        2. Добавить Пиццу в корзину
        3. Перейти в корзину
        4. Нажать на поле кол-ва товара пиццы "4 в 1"
        5. Ввести цифру 2
        6. Нажать на кнопку "Обновить корзину"
        Ожидаемый результат: Увеличивается сумма заказа
        """

        selenium=selenium
        selenium.get("https://pizzeria.skillbox.cc/")

        pizza = selenium.find_element(By.CSS_SELECTOR, "div > li:nth-child(5) > div")
        action_chains = ActionChains(selenium)
        action_chains.move_to_element(pizza).perform()
        selenium.find_element(By.CSS_SELECTOR,
                            'div > li:nth-child(5) > div > a.button.product_type_simple.add_to_cart_button.ajax_add_to_cart').click()
        time.sleep(2)
        selenium.find_element(By.CSS_SELECTOR, "#menu-item-29 > a").click()
        wait = WebDriverWait(selenium, 10)
        wait.until(EC.url_contains("https://pizzeria.skillbox.cc/cart/"))
        quantity_input = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "input.qty")))
        quantity_input.click()
        quantity_input.clear()
        quantity_input.send_keys("2")
        selenium.find_element(By.CSS_SELECTOR,
                              '#post-20 > div > div > div > div.woocommerce > form > table > tbody > tr:nth-child(2) > td > button').click()


    @allure.title("Удаление товара из корзины")
    def test_delete_button(self, selenium): #done
        """
        Шаги:
        1. Открыть главную страницу
        2. Добавить Пиццу в корзину
        3. Перейти в корзину
        4. Нажать на крестик (кнопка удаления товара) для пиццы "4 в 1"
        Ожидаемый результат: Товар удаляется из корзины. Сумма заказа уменьшается
        """
        selenium = selenium
        selenium.get("https://pizzeria.skillbox.cc/")

        pizza = selenium.find_element(By.CSS_SELECTOR, "div > li:nth-child(5) > div")
        action_chains = ActionChains(selenium)
        action_chains.move_to_element(pizza).perform()
        selenium.find_element(By.CSS_SELECTOR,
                              'div > li:nth-child(5) > div > a.button.product_type_simple.add_to_cart_button.ajax_add_to_cart').click()
        time.sleep(2)
        selenium.find_element(By.CSS_SELECTOR, "#menu-item-29 > a").click()
        wait = WebDriverWait(selenium, 10)
        wait.until(EC.url_contains("https://pizzeria.skillbox.cc/cart/"))
        remove_button = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR,
                                                               "#post-20 > div > div > div > div.woocommerce > form > table > tbody > tr.woocommerce-cart-form__cart-item.cart_item > td.product-remove > a")))
        remove_button.click()

    @allure.title("Переход на страницу десертов через вкладку 'Меню' через выпадающий селект")
    def test_select_menu_button(self, selenium): #done
        """
        Шаги:
        1. Навести мышку на селект "Меню"
        2. Нажать на кнопку "Десерты"
        Ожидаемый результат: Открывается страница каталога десертов
        """
        selenium=selenium
        selenium.get("https://pizzeria.skillbox.cc/cart/")
        actions = ActionChains(selenium)
        select_menu = selenium.find_element(By.XPATH, '//*[@id="menu-item-389"]/a')
        actions.move_to_element(select_menu).perform()
        selenium.find_element(By.XPATH, '//*[@id="menu-item-391"]').click()

    @allure.title("Переход к оплате из корзины")
    def test_pay_button(self, selenium): #done
        """
        # неавторизованный пользователь
        Шаги:
        1. Открыть главную страницу
        2. Добавить Пиццу в корзину
        3. Перейти в корзину
        4. Нажать на кнопку "Перейти к оплате"
        Ожидаемый результат: Открывается страница авторизации товара
        """
        selenium = selenium
        selenium.get("https://pizzeria.skillbox.cc/")

        pizza = selenium.find_element(By.CSS_SELECTOR, "div > li:nth-child(5) > div")
        action_chains = ActionChains(selenium)
        action_chains.move_to_element(pizza).perform()
        selenium.find_element(By.CSS_SELECTOR,
                              'div > li:nth-child(5) > div > a.button.product_type_simple.add_to_cart_button.ajax_add_to_cart').click()
        time.sleep(2)
        selenium.find_element(By.CSS_SELECTOR, "#menu-item-29 > a").click()
        wait = WebDriverWait(selenium, 10)
        wait.until(EC.url_contains("https://pizzeria.skillbox.cc/cart/"))
        selenium.find_element(By.XPATH,
                              '//*[@id="post-20"]/div/div/div/div[2]/div[2]/div/div/a').click()

    @allure.title("Оформление заказа")
    def test_placing_an_order(self, selenium): #done
        """
        # авторизованный пользователь. В корзине есть товар
        Шаги:
        1. Нажать на кнопку "Перейти к оплате"
        2. В поле "Имя" ввести валидное значение (Имя)
        3. В поле "Фамилия" ввести валидные значения (Фамилия)
        4. В селекте "Страна/Регион" выбрать валидные значения (Russia)
        5. В поле "Адрес" ввести валидные значения (Ямская 5. д5)
        6. В поле "Населенный пункт" ввести валидные значения (Москва)
        7. В поле "Область" ввести валидные значения (Московская)
        8. В поле "Почтовый индекс" ввести валидные значения (123456)
        9. В поле "Телефон" ввести валидные значения (79992225577)
        10. В поле "Адрес Почты" ввести валидные значения (qwerty@mail.ru)
        11. В поле "Дата" указать завтрашний день
        12. Выбрать радиобаттон "Оплата при доставке"
        13. Нажать на чекбокс согласия
        14. Нажать на кнопку "Оформить заказ"
        Ожидаемый результат: Заказ получен. Открывается страница с деталями заказа.
        """
        #авторизация пользователя
        selenium=selenium
        selenium.get("https://pizzeria.skillbox.cc/")
        selenium.find_element(By.CSS_SELECTOR,
                              '#menu-item-30 > a').click()
        wait = WebDriverWait(selenium, 10)
        wait.until(EC.url_contains("https://pizzeria.skillbox.cc/my-account/"))
        selenium.find_element(By.XPATH,
                              '//*[@id="username"]').send_keys("qwertymark")
        selenium.find_element(By.XPATH,
                              '//*[@id="password"]').send_keys("qwerty")
        selenium.find_element(By.XPATH,
                              '//*[@id="post-22"]/div/div/div/div/form/p[3]/button').click()

        time.sleep(3)

        #добавление товара в корзину
        selenium.find_element(By.XPATH,
                              '//*[@id="menu-item-26"]/a').click()
        wait = WebDriverWait(selenium, 10)
        wait.until(EC.url_contains("https://pizzeria.skillbox.cc/"))
        pizza = selenium.find_element(By.CSS_SELECTOR, "div > li:nth-child(5) > div")
        action_chains = ActionChains(selenium)
        action_chains.move_to_element(pizza).perform()
        selenium.find_element(By.CSS_SELECTOR,
                              'div > li:nth-child(5) > div > a.button.product_type_simple.add_to_cart_button.ajax_add_to_cart').click()
        time.sleep(2)

        #Оформление заказа
        selenium.find_element(By.XPATH,'//*[@id="menu-item-31"]/a').click()
        wait = WebDriverWait(selenium, 10)
        wait.until(EC.url_contains("https://pizzeria.skillbox.cc/checkout/"))
        selenium.find_element(By.XPATH,
                              '//*[@id="billing_first_name"]').send_keys("Mark")
        selenium.find_element(By.XPATH,
                              '//*[@id="billing_last_name"]').send_keys("Balde")
        selenium.find_element(By.CSS_SELECTOR,
                              'span.select2-selection__arrow').click()
        selenium.find_element(By.XPATH,
                              '/html/body/span/span/span[1]/input').send_keys("Russia")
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
                              '//*[@id="billing_email"]').send_keys("qwerty@mail.ru")
        selenium.find_element(By.XPATH,
                              '//*[@id="order_date"]').send_keys("30092025")
        selenium.find_element(By.XPATH,
                              '//*[@id="payment_method_cod"]').click()
        selenium.find_element(By.XPATH,
                              '//*[@id="terms"]').click()
        selenium.find_element(By.XPATH,
                              '//*[@id="place_order"]').click()