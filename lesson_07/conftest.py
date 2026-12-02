import pytest
from selenium import webdriver

import sys
from pathlib import Path


root_dir = Path(__file__).parent
sys.path.insert(0, str(root_dir))


@pytest.fixture
def driver():
    chrome_driver = webdriver.Chrome()
    chrome_driver.maximize_window()

    yield chrome_driver

    chrome_driver.quit()
