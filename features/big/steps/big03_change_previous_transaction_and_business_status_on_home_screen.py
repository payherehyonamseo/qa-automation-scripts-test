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


@given("launched app big2")
def step_lunched_app_big2(context):
    """Launch the application and initialize the Appium driver."""
    try:
        manager = DriverManager()
        context.driver = manager.initialize_driver()
        print("App launched successfully.")
        time.sleep(5)  # Ensure the app is fully launched
    except Exception as e:
        print(f"Failed to launch app: {e}")
        raise


@when('click on the specified TextView and wait')
def step_click_textview_and_wait(context):
    """Click on the specified TextView element and wait for 5 seconds."""
    try:
        if not is_driver_active(context.driver):
            print("Driver session is inactive. Restarting...")
            restart_driver(context)

        element = WebDriverWait(context.driver, 10).until(
            EC.presence_of_element_located((
                By.XPATH,
                "/hierarchy/android.widget.FrameLayout/android.widget.LinearLayout/android.widget.FrameLayout/android.widget.LinearLayout/android.widget.FrameLayout/android.view.ViewGroup/android.widget.FrameLayout/android.view.ViewGroup/android.view.ViewGroup/android.widget.LinearLayout/android.widget.TextView"
            ))
        )
        element.click()
        print("TextView clicked successfully.")

        time.sleep(5)  # Simple wait
    except TimeoutException:
        print("Timeout while waiting for the TextView element.")
        raise
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        raise


@then('the operation completes successfully')
def step_operation_completes_successfully(context):
    """Verify that the operation completes successfully."""
    try:
        if not is_driver_active(context.driver):
            raise Exception("Driver session is not active after the operation.")

        print("Operation completed successfully, and the driver session is active.")
    except Exception as e:
        print(f"Error during operation verification: {e}")
        raise


@when('click on the Print button for action and wait')
def step_click_print_button_and_wait(context):
    """Click on the Print button and wait for 5 seconds."""
    try:
        element = WebDriverWait(context.driver, 10).until(
            EC.presence_of_element_located((By.ID, "com.payhere.big:id/btn_print"))
        )
        element.click()
        print("Print button clicked successfully.")
        time.sleep(5)  # Simple wait
    except TimeoutException:
        print("Timeout while waiting for the Print button.")
        raise
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        raise


@when('click on the Refund button for action and wait')
def step_click_refund_button_and_wait(context):
    """Click on the Refund button and wait for 5 seconds."""
    try:
        element = WebDriverWait(context.driver, 10).until(
            EC.presence_of_element_located((By.ID, "com.payhere.big:id/btn_refund"))
        )
        element.click()
        print("Refund button clicked successfully.")
        time.sleep(5)  # Simple wait
    except TimeoutException:
        print("Timeout while waiting for the Refund button.")
        raise
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        raise


@when('click on the Confirm button for action and wait')
def step_click_confirm_button_and_wait(context):
    """Click on the Confirm button and wait for 5 seconds."""
    try:
        element = WebDriverWait(context.driver, 10).until(
            EC.presence_of_element_located((By.ID, "com.payhere.big:id/confirm"))
        )
        element.click()
        print("Confirm button clicked successfully.")
        time.sleep(5)  # Simple wait
    except TimeoutException:
        print("Timeout while waiting for the Confirm button.")
        raise
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        raise

@when('move to home screen')
def step_impl(context):
    # 5초 대기
    time.sleep(5)
    try:
        # ADB 명령 실행
        device_id = "2790001290"  # 대상 장치 ID
        os.system(f"adb -s {device_id} shell input keyevent 67")
        print("ADB command to move to home screen executed successfully.")
    except Exception as e:
        print(f"An error occurred while executing ADB command: {e}")
        raise

@when('click on close button at coordinates and wait')
def step_click_close_button_and_wait(context):
    """Click on the close button at specified coordinates and wait for 5 seconds."""
    try:
        # Ensure the driver session is active
        if not is_driver_active(context.driver):
            print("Driver session is inactive. Restarting...")
            restart_driver(context)

        # Perform tap action using coordinates (664, 72)
        context.driver.tap([(664, 72)])
        print("Close button tapped successfully at coordinates (664, 72).")

        # Wait for 5 seconds
        WebDriverWait(context.driver, 5).until(
            lambda driver: True  # Simple wait
        )
    except Exception as e:
        print(f"An unexpected error occurred while clicking the close button: {e}")
        raise

@when('click on the Confirm button and wait for 5 seconds')
def step_click_confirm_button_and_wait(context):
    """Click on the Confirm button and wait for 5 seconds."""
    try:
        # Ensure the driver session is active
        if not is_driver_active(context.driver):
            print("Driver session is inactive. Restarting...")
            restart_driver(context)

        # Wait for the Confirm button to be present and click it
        element = WebDriverWait(context.driver, 10).until(
            EC.presence_of_element_located((By.ID, "com.payhere.big:id/confirm"))
        )
        element.click()
        print("Confirm button clicked successfully.")

        # Wait for 5 seconds
        time.sleep(5)
    except TimeoutException:
        print("Timeout while waiting for the Confirm button.")
        raise
    except Exception as e:
        print(f"An unexpected error occurred while clicking the Confirm button: {e}")
        raise

@when('tap on business status coordinates and wait')
def step_tap_on_business_status_and_wait(context):
    """Tap on the 'business status' coordinates and wait for 5 seconds."""
    try:
        # Ensure the driver session is active
        if not is_driver_active(context.driver):
            print("Driver session is inactive. Restarting...")
            restart_driver(context)

        # Perform tap action using coordinates (522, 86)
        context.driver.tap([(522, 86)])
        print("Tapped on 'business status' at coordinates (522, 86).")

        # Wait for 5 seconds
        WebDriverWait(context.driver, 5).until(
            lambda driver: True  # Simple wait
        )
    except Exception as e:
        print(f"An unexpected error occurred while tapping on 'business status': {e}")
        raise

@when('click on the Confirm button and wait')
def step_click_confirm_button_and_wait(context):
    """Click on the Confirm button and wait for 5 seconds."""
    try:
        # Ensure the driver session is active
        if not is_driver_active(context.driver):
            print("Driver session is inactive. Restarting...")
            restart_driver(context)

        # Wait for the Confirm button to be present and click it
        element = WebDriverWait(context.driver, 10).until(
            EC.presence_of_element_located((By.ID, "com.payhere.big:id/confirm"))
        )
        element.click()
        print("Confirm button clicked successfully.")

        # Wait for 5 seconds
        WebDriverWait(context.driver, 5).until(
            lambda driver: True  # Simple wait
        )
    except TimeoutException:
        print("Timeout while waiting for the Confirm button.")
        raise
    except Exception as e:
        print(f"An unexpected error occurred while clicking the Confirm button: {e}")
        raise