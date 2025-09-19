"""
emet/driver_manager.py

DriverManager - class for manage of Selenium WebDriver.
"""

from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager


class DriverManager:
    def __init__(self, headless=True):
        self.headless = headless
        self.driver = None

    def get_driver(self):
        if self.driver is None:
            options = webdriver.ChromeOptions()
            if self.headless:
                options.add_argument("--headless=new")
            self.driver = webdriver.Chrome(options=options)
        return self.driver

    def quit(self):
        if self.driver:
            self.driver.quit()
            self.driver = None
