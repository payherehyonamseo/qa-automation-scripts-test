import time
import os
from behave import given, when, then
from selenium.common.exceptions import TimeoutException, InvalidSessionIdException, WebDriverException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from driver_manager import DriverManager

def restart_driver(context):
    """Restart the Appium driver if the session is invalid."""
    try:
        print("Restarting Appium driver...")
        manager = DriverManager()
        context.driver = manager.initialize_driver()
        print("Driver restarted successfully.")
    except Exception as e:
        print(f"Failed to restart driver: {e}")
        raise


def is_driver_active(driver):
    """Check if the Appium driver session is active."""
    try:
        driver.current_activity  # Attempt to fetch current activity
        return True
    except (InvalidSessionIdException, WebDriverException):
        return False


@given("launched app big5")
def step_lunched_app_big5(context):
    """Launch the application and initialize the Appium driver."""
    try:
        manager = DriverManager()
        context.driver = manager.initialize_driver()
        print("App launched successfully.")
        time.sleep(5)  # Ensure the app is fully launched
    except Exception as e:
        print(f"Failed to launch app: {e}")
        raise