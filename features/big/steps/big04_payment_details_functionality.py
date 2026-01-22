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


@given("launched app big3")
def step_lunched_app_big3(context):
    """Launch the application and initialize the Appium driver."""
    try:
        manager = DriverManager()
        context.driver = manager.initialize_driver()
        print("App launched successfully.")
        time.sleep(5)  # Ensure the app is fully launched
    except Exception as e:
        print(f"Failed to launch app: {e}")
        raise

@when('execute_adb_commands_with_intervals_to_input_9000000')
def step_execute_adb_commands_90000000(context):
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

@when('click on the ViewGroup and wait2')
def step_click_viewgroup2(context):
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

@when('execute_adb_payments_history_and_wait')
def step_execute_adb_payments_history_and_wait(context):
    """Execute ADB keyevent 131 and wait for 5 seconds."""
    try:
        device_id = "2790001290"  # Replace with your target device ID
        command = f"adb -s {device_id} shell input keyevent 131"

        # Execute the ADB command
        os.system(command)
        print(f"ADB command executed successfully: {command}")

        # Wait for 5 seconds
        time.sleep(5)
    except Exception as e:
        print(f"An error occurred while executing ADB keyevent 131: {e}")
        raise

@then('the operation completes successfully2')
def step_operation_completes_successfully2(context):
    """Verify that the operation completes successfully."""
    try:
        if not is_driver_active(context.driver):
            raise Exception("Driver session is not active after the operation.")

        print("Operation completed successfully, and the driver session is active.")
    except Exception as e:
        print(f"Error during operation verification: {e}")
        raise

@then('select_payment_history_successfully')
def step_select_payment_history_successfully(context):
    """Select the payment history and verify the operation."""
    try:
        # Wait for the element to be visible
        element = WebDriverWait(context.driver, 10).until(
            EC.presence_of_element_located((By.ID, "com.payhere.big:id/payment_status"))
        )

        # Perform the click action
        element.click()
        print("Payment history selected successfully.")
    except TimeoutException:
        print("Failed to find the payment history element within the timeout period.")
        raise
    except Exception as e:
        print(f"An error occurred while selecting the payment history: {e}")
        raise


@when(u'click_print_and_refund_buttons')
def step_impl(context):
    """Print 버튼, Refund 버튼, 그리고 Confirm 버튼을 클릭하고 각각 5초 대기"""
    try:
        # Print 버튼 클릭
        print_button = WebDriverWait(context.driver, 10).until(
            EC.element_to_be_clickable((By.ID, "com.payhere.big:id/btn_print"))
        )
        print_button.click()
        print("Print 버튼을 성공적으로 클릭했습니다.")
        time.sleep(5)  # 5초 대기

        # Refund 버튼 클릭
        refund_button = WebDriverWait(context.driver, 10).until(
            EC.element_to_be_clickable((By.ID, "com.payhere.big:id/btn_refund"))
        )
        refund_button.click()
        print("Refund 버튼을 성공적으로 클릭했습니다.")
        time.sleep(5)  # 5초 대기

        # Confirm 버튼 클릭
        confirm_button = WebDriverWait(context.driver, 10).until(
            EC.element_to_be_clickable((By.ID, "com.payhere.big:id/confirm"))
        )
        confirm_button.click()
        print("Confirm 버튼을 성공적으로 클릭했습니다.")
        time.sleep(5)  # 5초 대기

        # Execute ADB command to simulate Back key press (keyevent 4)
        os.system("adb -s 2790001290 shell input keyevent 4")
        print("ADB command executed successfully: Back key (keyevent 4)")

    except TimeoutException as e:
        print(f"버튼을 기다리는 동안 타임아웃이 발생했습니다: {e}")
        raise
    except Exception as e:
        print(f"버튼과 상호작용하는 동안 오류가 발생했습니다: {e}")
        raise