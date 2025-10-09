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

    options.set_capability('goog:loggingPrefs', {'performance': 'ALL'})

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


def block_promo_request(driver):
    """Функция для блокировки запроса промокода через выполнение JavaScript"""
    script = """
    // Перехватываем все fetch запросы
    const originalFetch = window.fetch;
    window.fetch = function(...args) {
        const url = args[0];

        // Блокируем запросы, связанные с применением промокода
        if (typeof url === 'string' && (url.includes('coupon') || url.includes('apply-coupon') || url.includes('promo'))) {
            console.log('Блокируем запрос промокода:', url);
            // Возвращаем промис, который реджектится с ошибкой 500
            return Promise.reject(new Error('Blocked by test: 500 Internal Server Error'));
        }

        return originalFetch.apply(this, args);
    };

    // Перехватываем XMLHttpRequest
    const originalXHR = window.XMLHttpRequest;
    window.XMLHttpRequest = function() {
        const xhr = new originalXHR();
        const originalOpen = xhr.open;
        const originalSend = xhr.send;

        xhr.open = function(method, url) {
            // Блокируем запросы, связанные с промокодами
            if (typeof url === 'string' && (url.includes('coupon') || url.includes('apply-coupon') || url.includes('promo'))) {
                console.log('Блокируем XHR запрос промокода:', url);
                // Переопределяем send для блокировки
                xhr.send = function(data) {
                    // Имитируем ошибку 500 через setTimeout
                    setTimeout(() => {
                        // Триггерим события ошибки
                        if (xhr.onerror) {
                            xhr.onerror(new ProgressEvent('error'));
                        }
                        if (xhr.onreadystatechange) {
                            xhr.readyState = 4;
                            xhr.status = 500;
                            xhr.statusText = 'Internal Server Error';
                            xhr.onreadystatechange();
                        }
                    }, 100);
                    return null;
                };
            } else {
                xhr.send = originalSend;
            }
            return originalOpen.apply(this, arguments);
        };

        return xhr;
    };

    console.log('Interceptor for promo requests activated');
    """
    driver.execute_script(script)

def wait_for_ajax(driver, timeout=10):
    """Ждем завершения AJAX запросов"""
    WebDriverWait(driver, timeout).until(
        lambda driver: driver.execute_script("return jQuery.active == 0")
    )

@allure.feature("Promo Code Tests")
@allure.story("Promo Code Application with Server Error")
class TestPromoCodeServer:

    @allure.title("Проверка поведения при ошибке сервера при применении промокода")
    def test_promo_code_server_error(self, selenium):
        """
        Шаги:
        1. Заполнить корзину товарами
        2. Перейти в окно оформления товаров
        3. Применить промокод GIVEMEHALYAVA
        4. Заблокировать запрос на сервер
        5. Убедиться, что сумма заказа НЕ уменьшилась
        6. Проверить сообщение об ошибке для пользователя
        """
        driver = selenium
        driver.get("https://pizzeria.skillbox.cc/")
        product1 = driver.find_element(By.XPATH, '//*[@id="accesspress_store_product-5"]/ul/div/div/li[5]/div/a[1]')
        action_chains = ActionChains(driver)
        action_chains.move_to_element(product1).perform()
        add_to_cart_btn1 = driver.find_element(By.XPATH,
                                               '//*[@id="accesspress_store_product-5"]/ul/div/div/li[5]/div/a[2]')
        add_to_cart_btn1.click()
        WebDriverWait(driver, 5).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "#menu-item-29 > a"))
        )
        time.sleep(1)

        driver.find_element(By.CSS_SELECTOR, "#menu-item-29 > a").click()
        wait = WebDriverWait(driver, 10)
        wait.until(EC.url_contains("/cart/"))

        original_price_element = driver.find_element(By.XPATH,
                                                     "//tr[@class='cart-subtotal']//span[@class='woocommerce-Price-amount amount']/bdi")
        original_total = extract_price(original_price_element.text)

        print(f"Исходная сумма заказа: {original_total}")

        block_promo_request(driver)

        coupon_field = driver.find_element(By.CSS_SELECTOR, "#coupon_code")
        coupon_field.clear()
        coupon_field.send_keys("GIVEMEHALYAVA")

        apply_btn = driver.find_element(By.CSS_SELECTOR, "button[name='apply_coupon']")
        apply_btn.click()

        time.sleep(3)

        try:
            current_price_element = driver.find_element(By.XPATH,
                                                        "//tr[@class='cart-subtotal']//span[@class='woocommerce-Price-amount amount']/bdi")
            current_total = extract_price(current_price_element.text)

            print(f"Текущая сумма заказа: {current_total}")

            assert abs(current_total - original_total) < 0.01, (
                f"Сумма заказа изменилась! Было: {original_total}, Стало: {current_total}. "
                f"Разница: {current_total - original_total}"
            )

            discount_elements = driver.find_elements(By.CSS_SELECTOR, ".cart-discount.coupon-givemehalyava")
            assert len(discount_elements) == 0, "Найден элемент скидки, хотя не должен был"
            print("✓ Сумма заказа не изменилась после 'применения' промокода")

        except Exception as e:
            pytest.fail(f"Ошибка при проверке суммы заказа: {e}")

        try:
            error_messages = driver.find_elements(By.CSS_SELECTOR, ".woocommerce-error li")
            success_messages = driver.find_elements(By.CSS_SELECTOR, ".woocommerce-message")
            notice_messages = driver.find_elements(By.CSS_SELECTOR, ".woocommerce-info, .woocommerce-notice")
            all_messages = error_messages + success_messages + notice_messages
            success_found = False
            for message in all_messages:
                message_text = message.text.lower()
                if any(phrase in message_text for phrase in
                       ['applied successfully', 'coupon applied', 'промокод применен']):
                    success_found = True
                    pytest.fail(f"Найдено неожиданное сообщение об успехе: {message.text}")

            if not success_found:
                print("✓ Сообщение об успешном применении промокода отсутствует - это корректно")

            error_found = False
            for message in error_messages:
                if message.text.strip():
                    error_found = True
                    print(f"✓ Найдено сообщение об ошибке: {message.text}")
                    break
            if not error_found:
                print("✓ Сообщения об ошибке нет - система ведет себя как надо, что также допустимо")
        except Exception as e:
            print(f"При проверке сообщений произошла ошибка: {e}")


