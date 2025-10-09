from selenium.webdriver import Chrome
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service as ChromeService

selenium = Chrome(service=ChromeService(ChromeDriverManager().install))