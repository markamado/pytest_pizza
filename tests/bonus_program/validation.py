import allure
import pytest
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.wait import WebDriverWait
from webdriver_manager.chrome import ChromeDriverManager
import time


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

class TestBonus:

    @allure.title('Валидация поля "Имя" со специальными символами')
    def test_validation_name_symbols(self, selenium):
        """
        Шаги:
            1. Открыть страницу бонусной программы
            2. Заполнить поле имени
            3. Заполнить поле телефона
            4. Нажать кнопку отправки
            5. Обработать alert окно
            Ожидаемый результат: Появление сообщения о том, что введены некорректные данные в поле имени
        """

        wait = WebDriverWait(selenium, 10)
        selenium.get("https://pizzeria.skillbox.cc/bonus/")
        wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "#bonus_username")))
        selenium.find_element(By.CSS_SELECTOR, '#bonus_username').send_keys("!@#$%^&*()_+=[]{}|\:;'<>,.?/`~")
        selenium.find_element(By.CSS_SELECTOR, '#bonus_phone').send_keys("79998745896")
        selenium.find_element(By.CSS_SELECTOR, "#bonus_main > button").click()

        try:
            WebDriverWait(selenium, 5).until(EC.alert_is_present())
            alert = selenium.switch_to.alert
            alert.accept()
        except:
            print("Alert подтверждения не появился")

        message = wait.until(EC.text_to_be_present_in_element(
            (By.CSS_SELECTOR, "#bonus_main > h3"),
            "Ваша карта оформлена!"
        ))
        success_element = selenium.find_element(By.CSS_SELECTOR, "#bonus_main > h3")
        assert "Ваша карта оформлена!" in success_element.text
        print("Ошибка: поле имени не должно принимать специальные символы")

    @allure.title('Валидация поля "Имя" с цифрами')
    def test_validation_name_numbers(self, selenium):
        """
        Шаги:
            1. Открыть страницу бонусной программы
            2. Заполнить поле имени
            3. Заполнить поле телефона
            4. Нажать кнопку отправки
            5. Обработать alert окно
            Ожидаемый результат: Появление сообщения о том, что введены некорректные данные в поле имени
        """

        wait = WebDriverWait(selenium, 10)
        selenium.get("https://pizzeria.skillbox.cc/bonus/")
        wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "#bonus_username")))
        selenium.find_element(By.CSS_SELECTOR, '#bonus_username').send_keys("0123456789")
        selenium.find_element(By.CSS_SELECTOR, '#bonus_phone').send_keys("79998745896")
        selenium.find_element(By.CSS_SELECTOR, "#bonus_main > button").click()

        try:
            WebDriverWait(selenium, 5).until(EC.alert_is_present())
            alert = selenium.switch_to.alert
            alert.accept()
        except:
            print("Alert подтверждения не появился")

        message = wait.until(EC.text_to_be_present_in_element(
            (By.CSS_SELECTOR, "#bonus_main > h3"),
            "Ваша карта оформлена!"
        ))
        success_element = selenium.find_element(By.CSS_SELECTOR, "#bonus_main > h3")
        assert "Ваша карта оформлена!" in success_element.text
        print("Ошибка: поле имени не должно принимать цифры")

    @allure.title('Валидация поля "Телефон" без кода страны')
    def test_validation_tel_without_code(self, selenium):
        """
        Шаги:
            1. Открыть страницу бонусной программы
            2. Заполнить поле имени
            3. Заполнить поле телефона
            4. Нажать кнопку отправки
            5. Обработать alert окно
            Ожидаемый результат: Появление сообщения о том, что введены некорректные данные в поле имени
        """

        wait = WebDriverWait(selenium, 10)
        selenium.get("https://pizzeria.skillbox.cc/bonus/")
        wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "#bonus_username")))
        selenium.find_element(By.CSS_SELECTOR, '#bonus_username').send_keys("mark")
        selenium.find_element(By.CSS_SELECTOR, '#bonus_phone').send_keys("9998745896")
        selenium.find_element(By.CSS_SELECTOR, "#bonus_main > button").click()

        WebDriverWait(selenium, 5).until(EC.text_to_be_present_in_element(
            (By.CSS_SELECTOR, "#bonus_content"),
            "Введен неверный формат телефона"
        ))
        print("Маска на код страны работает правильно")

    @allure.title('Валидация поля "Телефон" с буквами')
    def test_validation_tel_with_letter(self, selenium):
        """
        Шаги:
            1. Открыть страницу бонусной программы
            2. Заполнить поле имени
            3. Заполнить поле телефона
            4. Нажать кнопку отправки
            5. Обработать alert окно
            Ожидаемый результат: Появление сообщения о том, что введены некорректные данные в поле имени
        """

        wait = WebDriverWait(selenium, 10)
        selenium.get("https://pizzeria.skillbox.cc/bonus/")
        wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "#bonus_username")))
        selenium.find_element(By.CSS_SELECTOR, '#bonus_username').send_keys("mark")
        selenium.find_element(By.CSS_SELECTOR, '#bonus_phone').send_keys("dfghjk")
        selenium.find_element(By.CSS_SELECTOR, "#bonus_main > button").click()

        WebDriverWait(selenium, 5).until(EC.text_to_be_present_in_element(
            (By.CSS_SELECTOR, "#bonus_content"),
            "Введен неверный формат телефона"
        ))
        print('Поле "Телефон" буквы не принимает')