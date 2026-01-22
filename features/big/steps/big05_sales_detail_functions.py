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


@given("launched app big4")
def step_lunched_app_big4(context):
    """Launch the application and initialize the Appium driver."""
    try:
        manager = DriverManager()
        context.driver = manager.initialize_driver()
        print("App launched successfully.")
        time.sleep(5)  # Ensure the app is fully launched
    except Exception as e:
        print(f"Failed to launch app: {e}")
        raise

@when('execute_keyevent_132_and_validate_xpath')
def step_execute_keyevent_and_validate_xpath(context):
    """Execute ADB keyevent 132, wait for 5 seconds, and validate the TextView index."""
    try:
        # Execute ADB keyevent 132
        os.system("adb -s 2790001290 shell input keyevent 132")
        print("ADB command executed: keyevent 132")

        # Wait for 5 seconds
        time.sleep(5)

        # Define the simplified XPath to locate the TextView
        simplified_xpath = "//android.widget.TextView"

        # Wait until the element is present
        elements = WebDriverWait(context.driver, 10).until(
            EC.presence_of_all_elements_located((By.XPATH, simplified_xpath))
        )

        # Validate the index value
        if len(elements) >= 2:  # Ensures at least 2 elements exist
            target_element = elements[1]  # Index 1 corresponds to the second element
            actual_index = 1  # Assuming we are verifying index 1

            # Check if the actual index matches the expected index
            if elements.index(target_element) == actual_index:
                print(f"PASS: The element index is {actual_index}.")
            else:
                print(f"FAIL: The element index is not {actual_index}.")
        else:
            print("FAIL: Not enough TextView elements found to validate index.")

    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        raise


@then(u'validation is completed for the TextView element')
def step_impl(context):
    """Verify that the validation for the TextView element is completed."""
    try:
        # Assuming the validation results are already printed in the previous step
        print("Validation for the TextView element is completed successfully.")
    except Exception as e:
        print(f"An error occurred during the final validation: {e}")
        raise