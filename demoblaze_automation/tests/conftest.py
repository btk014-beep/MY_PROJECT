import pytest
from selenium import webdriver


@pytest.fixture(scope="function")
def driver():
    """אתחול וסגירת דפדפן נקי ומקוסם לכל בדיקה נפרדת גלויה"""
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")
    options.add_argument("--disable-blink-features=AutomationControlled")

    driver = webdriver.Chrome(options=options)
    driver.implicitly_wait(4)

    yield driver
    driver.quit()
