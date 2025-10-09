from email import parser

from selenium.webdriver import Remote
import pytest

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.chrome.options import Options

@pytest.fixture()
def selenium(pytestconfig):
    options = Options()
    options.page_load_strategy = ""
    selenium = Remote(command_executor=pytestconfig.getini("selenium_url"))
    yield selenium
    selenium.quit()