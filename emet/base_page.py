"""
emet/base_page.py

BasePage - common methods for working with pages
"""
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.timeout = 10

    def safe_get(self, url):
        self.driver.get(url)

    def find_element(self, by, value):
        by_map = {
            "css": By.CSS_SELECTOR,
            "xpath": By.XPATH,
            "id": By.ID,
            "name": By.NAME,
            "class": By.CLASS_NAME,
            "tag": By.TAG_NAME,
            "link": By.LINK_TEXT
        }
        return WebDriverWait(self.driver, self.timeout).until(
            EC.presence_of_element_located((by_map[by], value))
        )

    def find_elements(self, by, value):
        by_map = {
            "css": By.CSS_SELECTOR,
            "xpath": By.XPATH,
            "id": By.ID,
            "name": By.NAME,
            "class": By.CLASS_NAME,
            "tag": By.TAG_NAME,
            "link": By.LINK_TEXT
        }
        return WebDriverWait(self.driver, self.timeout).until(
            EC.presence_of_all_elements_located((by_map[by], value))
        )

