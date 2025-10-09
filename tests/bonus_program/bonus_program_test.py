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

    @allure.title("Проверка бонусной программы")
    def test_bonus_program(self, selenium):
        """
        Шаги:
            1. Открыть страницу бонусной программы
            2. Заполнить поле имени
            3. Заполнить поле телефона
            4. Нажать кнопку отправки
            5. Обработать alert окно
            Ожидаемый результат: Появление сообщения об успешной регистрации
        """


        wait = WebDriverWait(selenium, 10)
        selenium.get("https://pizzeria.skillbox.cc/bonus/")
        wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "#bonus_username")))
        selenium.find_element(By.CSS_SELECTOR, '#bonus_username').send_keys("Mark Balde")
        selenium.find_element(By.CSS_SELECTOR, '#bonus_phone').send_keys("79998745896")
        selenium.find_element(By.CSS_SELECTOR, "#bonus_main > button").click()

        #Закрываем alert окно
        try:
            # Ждем появления alert
            WebDriverWait(selenium, 5).until(EC.alert_is_present())
            alert = selenium.switch_to.alert

            # Получаем текст alert
            alert_text = alert.text
            print(f"✓ Alert текст: {alert_text}")

            assert "Заявка отправлена" in alert_text
            assert "оформления карты" in alert_text

            # Принимаем alert (нажимаем OK)
            alert.accept()
            print("✓ Alert успешно закрыт")

        except:
            print("✓ Alert не появился, продолжаем выполнение")

        success_message = wait.until(EC.text_to_be_present_in_element(
            (By.CSS_SELECTOR, "#bonus_main > h3"),
            "Ваша карта оформлена!"
        ))
        success_element = selenium.find_element(By.CSS_SELECTOR, "#bonus_main > h3")
        assert "Ваша карта оформлена!" in success_element.text
        print("✓ Сообщение об успешной регистрации появилось")

