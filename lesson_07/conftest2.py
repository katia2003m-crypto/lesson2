import pytest
from selenium import webdriver
import sys
from pathlib import Path


root_dir = Path(__file__).parent
sys.path.insert(0, str(root_dir))


@pytest.fixture
def driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--incognito")

    prefs = {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False,
        "profile.password_manager_leak_detection": False
    }
    options.add_experimental_option("prefs", prefs)

    chrome_driver = webdriver.Chrome(options=options)
    chrome_driver.maximize_window()

    yield chrome_driver

    chrome_driver.quit()
