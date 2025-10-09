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
    @allure.title("Появляющаяся кнопка 'В корзину' в слайдере выбора пицц")
    def test_pizza_selection_slider(self, selenium): #done
        """
        Шаги:
        1. Открыть страницу https://pizzeria.skillbox.cc/
        2. Навести мышку на иконку пиццы "4 в 1"
        Ожидаемый результат: Появляется кнопка "В корзину"
        """
        driver = selenium
        driver.get("https://pizzeria.skillbox.cc/")
        el1 = driver.find_element(By.CSS_SELECTOR, "div > li:nth-child(5) > div")
        action_chains = ActionChains(driver)
        action_chains.move_to_element(el1).perform()

    @allure.title("Переключения слайдера вправо")
    def test_right_slider(self, selenium): #done
        """
        Шаги:
        1. Навести мышку на каталог пицц
        2. Нажать на кнопку слайдера "Вправо"
        Ожидаемый результат: Слайдер сдвигается направо
        """
        driver = selenium
        driver.get("https://pizzeria.skillbox.cc/")
        catalog_pizza = driver.find_element(By.CSS_SELECTOR, "#accesspress_store_product-5 > ul")
        action_chains = ActionChains(driver)
        action_chains.move_to_element(catalog_pizza).perform()
        driver.find_element(By.CSS_SELECTOR, '#accesspress_store_product-5 > ul > a.slick-next').click()

    @allure.title("Переключения слайдера влево")
    def test_left_slider(self, selenium): #done
        """
        Шаги:
        1. Навести мышку на каталог пицц
        2. Нажать на кнопку слайдера "Влево"
        Ожидаемый результат: Слайдер сдвигается налево
        """
        driver = selenium
        driver.get("https://pizzeria.skillbox.cc/")
        catalog_pizza = driver.find_element(By.CSS_SELECTOR, "#accesspress_store_product-5 > ul")
        action_chains = ActionChains(driver)
        action_chains.move_to_element(catalog_pizza).perform()
        driver.find_element(By.CSS_SELECTOR, '#accesspress_store_product-5 > ul > a.slick-prev').click()

    @allure.title("Добавление товара в корзину")
    def test_adding_item_to_cart(self, selenium): #done
        """
        Шаги:
        1. Навести мышку на иконку пиццы "4 в 1"
        2. Нажать на кнопку "В корзину"
        Ожидаемый результат: Пицца добавляется в корзину
        """
        driver = selenium
        driver.get("https://pizzeria.skillbox.cc/")
        el1 = driver.find_element(By.CSS_SELECTOR, "div > li:nth-child(5) > div")
        action_chains = ActionChains(driver)
        action_chains.move_to_element(el1).perform()
        driver.find_element(By.CSS_SELECTOR, 'div > li:nth-child(5) > div > a.button.product_type_simple.add_to_cart_button.ajax_add_to_cart').click()

    @allure.title("Добавление нескольких товаров в корзину")
    def test_adding_multiple_items_to_cart(self, selenium): #done
        """
        Шаги:
        1. Навести мышку на иконку пиццы "4 в 1"
        2. Нажать на кнопку "В корзину"
        3. Навести мышку на каталог пицц
        4. Нажать правую кнопку слайдера
        5. Нажать на кнопку "В корзину" в окне "Пеперонни"
        Ожидаемый результат: Пиццы добавляются в корзину
        """
        driver = selenium
        driver.get("https://pizzeria.skillbox.cc/")
        el1 = driver.find_element(By.CSS_SELECTOR, "div > li:nth-child(5) > div")
        action_chains = ActionChains(driver)
        action_chains.move_to_element(el1).perform()
        driver.find_element(By.CSS_SELECTOR, 'div > li:nth-child(5) > div > a.button.product_type_simple.add_to_cart_button.ajax_add_to_cart').click()
        driver.find_element(By.CSS_SELECTOR, '#accesspress_store_product-5 > ul > a.slick-next').click()
        r_slider = driver.find_element(By.CSS_SELECTOR, "#accesspress_store_product-5 > ul")
        action_chains = ActionChains(driver)
        action_chains.move_to_element(r_slider).perform()
        driver.find_element(By.CSS_SELECTOR, 'div > li:nth-child(9) > div > a.button.product_type_simple.add_to_cart_button.ajax_add_to_cart').click()

    @allure.title("Перейти в раздел 'Подробнее'")
    def test_go_to_more_details(self, selenium): #done
        """
        Шаги:
        1. Открыть страницу https://pizzeria.skillbox.cc/
        2. Навести мышку на иконку пиццы "4 в 1"
        3. Нажать на кнопку "В корзину"
        4. Нажать на кнопку "Подробнее"
        Ожидаемый результат: Открывается раздел или окошко с подробной информацией о конкретной пицце
        """
        driver = selenium
        driver.get("https://pizzeria.skillbox.cc/")
        catalog_pizza = driver.find_element(By.CSS_SELECTOR, "div > li:nth-child(5) > div")
        action_chains = ActionChains(driver)
        action_chains.move_to_element(catalog_pizza).perform()
        add_to_cart_button = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.XPATH,'//*[@id="accesspress_store_product-5"]/ul/div/div/li[5]/div/a[2]'))
        )
        add_to_cart_button.click()
        details_button = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(
                (By.XPATH, '//*[@id="accesspress_store_product-5"]/ul/div/div/li[5]/div/a[3]'))
        )
        details_button = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable(
                (By.XPATH, '//*[@id="accesspress_store_product-5"]/ul/div/div/li[5]/div/a[3]'))
        )
        details_button.click()

    @allure.title("Переход к описанию пиццы '4 в 1' в слайдере")
    def test_pizza_4in1_description(self, selenium): #done
        """
        Шаги:
        1. Открыть страницу https://pizzeria.skillbox.cc/
        2. Нажать на иконку пиццы "4 в 1"
        Ожидаемый результат: Открывается страница с описанием пиццы "4 в 1"
        """
        driver = selenium
        driver.get("https://pizzeria.skillbox.cc/")
        driver.find_element(By.XPATH,
                            '//*[@id="accesspress_store_product-5"]/ul/div/div/li[5]/div/a[1]').click()

    @allure.title("Выбор колбасного борта для пиццы '4 в 1'")
    def test_choosing_sausage_rim(self, selenium): #done
        """
        Шаги:
        1. Нажать на картинку пиццы "4 в 1"
        2. Нажать на селект выбора борта
        3. Нажать на кнопку "Колбасный"
        Ожидаемый результат: В селекте меняется вид борта и меняется итоговая сумма пиццы
        """
        driver = selenium
        driver.get("https://pizzeria.skillbox.cc/")
        driver.find_element(By.XPATH,
                            '//*[@id="accesspress_store_product-5"]/ul/div/div/li[5]/div/a[1]').click()
        wait = WebDriverWait(selenium, 10)
        wait.until(EC.url_contains("https://pizzeria.skillbox.cc/product/%d0%bf%d0%b8%d1%86%d1%86%d0%b0-4-%d0%b2-1/"))
        driver.find_element(By.CSS_SELECTOR, '#board_pack').click()
        sausage_board = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located((By.XPATH, '//*[@id="board_pack"]/option[3]'))
        )
        sausage_board.click()

    @allure.title("Выбор сырного борта для пиццы '4 в 1'")
    def test_choosing_cheesy_rim(self, selenium): #done
        """
        Шаги:
        1. Нажать на картинку пиццы "4 в 1"
        2. Нажать на селект выбора борта
        3. Нажать на кнопку "Сырный"
        Ожидаемый результат: В селекте меняется вид борта и меняется итоговая сумма пиццы
        """
        driver = selenium
        driver.get("https://pizzeria.skillbox.cc/")
        driver.find_element(By.XPATH,
                            '//*[@id="accesspress_store_product-5"]/ul/div/div/li[5]/div/a[1]').click()
        wait = WebDriverWait(selenium, 10)
        wait.until(EC.url_contains("https://pizzeria.skillbox.cc/product/%d0%bf%d0%b8%d1%86%d1%86%d0%b0-4-%d0%b2-1/"))
        driver.find_element(By.CSS_SELECTOR, '#board_pack').click()
        cheesy_board = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located((By.XPATH, '//*[@id="board_pack"]/option[2]'))
        )
        cheesy_board.click()

    @allure.title("Добавление пиццы в корзину с дополнительными опциями")
    def test_adding_to_cart_with_extra_options(self, selenium):
        """
        Шаги:
        1. Нажать на картинку пиццы "4 в 1"
        2. Нажать на селект выбора борта
        3. Нажать на кнопку "Сырный"
        4. Нажать на кнопку "В корзину"
        Ожидаемый результат: Пицца добавляется в корзину с сырным бортом
        """
        driver = selenium
        driver.get("https://pizzeria.skillbox.cc/")
        driver.find_element(By.XPATH,
                            '//*[@id="accesspress_store_product-5"]/ul/div/div/li[5]/div/a[1]').click()
        wait = WebDriverWait(selenium, 10)
        wait.until(EC.url_contains("https://pizzeria.skillbox.cc/product/%d0%bf%d0%b8%d1%86%d1%86%d0%b0-4-%d0%b2-1/"))
        driver.find_element(By.CSS_SELECTOR, '#board_pack').click()
        cheesy_board = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located((By.XPATH, '//*[@id="board_pack"]/option[2]'))
        )
        cheesy_board.click()
        driver.find_element(By.XPATH, '//*[@id="product-425"]/div[2]/form/button').click()

    @allure.title("Регистрация Аккаунта")
    def test_account_registration(self, selenium): #done
        """
        Шаги:
        1. Нажать кнопку "Мой Аккаунт"
        2. Нажать кнопку "Зарегистрироваться"
        3. В поле "Имя пользователя" ввести валидные значения (Имя)
        4. В поле "Адрес почты" ввести валидные значения (e-mail)
        5. В поле "Пароль" ввести валидные значения (Пароль)
        6. Нажать кнопку "Зарегистрироваться"
        Ожидаемый результат: Регистрация завершена
        """
        driver = selenium
        driver.get("https://pizzeria.skillbox.cc/")
        driver.find_element(By.CSS_SELECTOR, '#menu-item-30 > a').click()
        wait = WebDriverWait(driver, 10)
        wait.until(EC.url_contains("https://pizzeria.skillbox.cc/my-account/"))
        driver.find_element(By.CSS_SELECTOR, 'form > p:nth-child(5) > button').click()
        wait = WebDriverWait(driver, 10).until(
            EC.url_contains("https://pizzeria.skillbox.cc/register/")
        )
        driver.find_element(By.XPATH, "//*[@id='reg_username']").send_keys("Mark Balde")
        driver.find_element(By.XPATH, '//*[@id="reg_email"]').send_keys("Markbalde@mail.ru")
        driver.find_element(By.XPATH, '//*[@id="reg_password"]').send_keys("qwerty")
        driver.find_element(By.CSS_SELECTOR, 'p.woocommerce-FormRow.form-row > button').click()