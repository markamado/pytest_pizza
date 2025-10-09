import pytest
import logging
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
#from utils.logger import setup_logging

pytest_plugins = []

def pytest_addoption(parser):
    parser.addini("selenium_url", "Selenium Hub url")
    parser.addini("browser_name", "Browser name for test")
    parser.addini("browser_version", "Browser version for test")

@pytest.fixture(scope="function")
def selenium():
    #setup_logging()
    logger = logging.getLogger(__name__)

    #logger.info("Setting up Chrome driver")
    #options = webdriver.ChromeOptions()
    #options.add_argument("--start-maximized")
    #options.add_argument("--disable-notifications")

    #selenium = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
    #selenium.implicitly_wait(10)

    #logger.info("Navigating to pizzeria website")
    #selenium.get("https://pizzeria.skillbox.cc/")

    #yield selenium

    #logger.info("Closing browser")
    #selenium.quit()