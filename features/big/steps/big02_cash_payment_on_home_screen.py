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


@given("lunched app big1")
def step_lunched_app_big1(context):
    """Launch the application and initialize the Appium driver."""
    try:
        manager = DriverManager()
        context.driver = manager.initialize_driver()
        print("App launched successfully.")
        time.sleep(5)  # Ensure the app is fully launched
    except Exception as e:
        print(f"Failed to launch app: {e}")
        raise


@when('execute adb commands with intervals')
def step_execute_adb_commands(context):
    """Execute a series of ADB commands with 5-second intervals."""
    try:
        # Corrected ADB command list with missing comma
        commands = [
            "adb -s 2790001290 shell input keyevent 7",
            "adb -s 2790001290 shell input keyevent 8",
            "adb -s 2790001290 shell input keyevent 9",
            "adb -s 2790001290 shell input keyevent 10",
            "adb -s 2790001290 shell input keyevent 11",
            "adb -s 2790001290 shell input keyevent 12",
            "adb -s 2790001290 shell input keyevent 13",
            "adb -s 2790001290 shell input keyevent 14",
            "adb -s 2790001290 shell input keyevent 15",
            "adb -s 2790001290 shell input keyevent 16",
            "adb -s 2790001290 shell input keyevent 66"
        ]

        for command in commands:
            success = False
            start_time = time.time()
            while not success:
                try:
                    result = os.system(command)
                    if result == 0:  # Command executed successfully
                        success = True
                        print(f"Successfully executed: {command}")
                except Exception as e:
                    print(f"Error executing command {command}: {e}")
                    raise
                if time.time() - start_time > 10:  # Timeout after 10 seconds
                    raise TimeoutError(f"Failed to execute command within timeout: {command}")

            # Wait 5 seconds between commands
            time.sleep(5)
    except Exception as e:
        print(f"An unexpected error occurred during ADB execution: {e}")
        raise


@when('click on the ViewGroup and wait')
def step_click_viewgroup(context):
    """Click on the specified ViewGroup element and wait."""
    try:
        # Ensure Appium session is active
        if context.driver is None or not is_driver_active(context.driver):
            print("Appium session is not active. Restarting...")
            restart_driver(context)

        # Wait for the element and click
        element = WebDriverWait(context.driver, 10).until(
            EC.presence_of_element_located((
                By.XPATH,
                "/hierarchy/android.widget.FrameLayout/android.widget.LinearLayout/android.widget.FrameLayout/android.widget.LinearLayout/android.widget.FrameLayout/android.view.ViewGroup/android.widget.FrameLayout/android.view.ViewGroup/androidx.recyclerview.widget.RecyclerView/android.view.ViewGroup[2]/android.view.ViewGroup"
            ))
        )
        element.click()
        print("ViewGroup clicked successfully.")

        # Wait 5 seconds
        time.sleep(5)
    except TimeoutException:
        print("Timeout while waiting for the ViewGroup element.")
        raise
    except InvalidSessionIdException:
        print("Invalid session detected. Restarting Appium session...")
        restart_driver(context)
        raise
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        raise

@when('click on the print button and wait')
def step_click_print_button(context):
    """Click on the print button and wait for 5 seconds."""
    try:
        # Ensure Appium session is active
        if context.driver is None:
            print("Appium session is not active. Restarting...")
            restart_driver(context)

        # Wait for the element and click
        element = WebDriverWait(context.driver, 10).until(
            EC.presence_of_element_located((By.ID, "com.payhere.big:id/mb_print"))
        )
        element.click()
        print("Print button clicked successfully.")

        # Wait 5 seconds
        time.sleep(5)
    except TimeoutException:
        print("Timeout while waiting for the print button element.")
        raise
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        raise

@when('click on the close button and wait')
def step_click_close_button(context):
    """Click on the close button and wait for 5 seconds."""
    try:
        # Ensure Appium session is active
        if context.driver is None:
            print("Appium session is not active. Restarting...")
            restart_driver(context)

        # Wait for the element and click
        element = WebDriverWait(context.driver, 10).until(
            EC.presence_of_element_located((By.ID, "com.payhere.big:id/mb_close"))
        )
        element.click()
        print("Close button clicked successfully.")

        # Wait 5 seconds
        time.sleep(5)

    except TimeoutException:
        print("Timeout while waiting for the close button element.")
        raise
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        raise