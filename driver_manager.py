from appium import webdriver
from appium.options.android import UiAutomator2Options
from config.capabilities import capabilities, appium_server_url

class DriverManager:
    def __init__(self):
        self.options = UiAutomator2Options().load_capabilities(capabilities)
        self.driver = None

    def initialize_driver(self):
        """
        Appium 드라이버 초기화
        """
        if not self.driver:
            self.driver = webdriver.Remote(appium_server_url, options=self.options)
        return self.driver

    def quit_driver(self):
        """
        Appium 드라이버 종료
        """
        if self.driver:
            self.driver.quit()
            self.driver = None