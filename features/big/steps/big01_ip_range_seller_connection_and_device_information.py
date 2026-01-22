import time
import os
from behave import given, when, then
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import NoSuchElementException
from driver_manager import DriverManager

@given("lunched app big")
def step_lunched_app_big(context):
    try:
        # DriverManager를 사용하여 드라이버 초기화
        manager = DriverManager()
        context.driver = manager.initialize_driver()
        print("App launched successfully.")
        time.sleep(5)  # 앱이 안정적으로 실행될 시간을 확보
    except Exception as e:
        print(f"Failed to launch app: {e}")
        raise


@when('tap on the keypad IP element')
def step_impl(context):
    try:
        print("Waiting for the keypad IP element...")
        # Appium WebDriver에서 지정된 ID를 가진 요소를 대기하고 클릭
        element = WebDriverWait(context.driver, 10).until(
            EC.presence_of_element_located((By.ID, "com.payhere.big:id/ll_keypad_ip"))
        )
        element.click()

        # 5초 대기
        WebDriverWait(context.driver, 5).until(
            lambda driver: True
        )
    except TimeoutException:
        print("Timeout occurred while waiting for the keypad IP element.")
        print("Page source for debugging:")
        print(context.driver.page_source)  # 현재 화면의 소스 출력
        raise
    except NoSuchElementException:
        print("The keypad IP element was not found.")
        raise
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        raise

@when('tap on the confirm button')
def step_impl(context):
    try:
        # `com.payhere.big:id/confirm` 요소를 찾아 클릭
        element = WebDriverWait(context.driver, 10).until(
            EC.presence_of_element_located((By.ID, "com.payhere.big:id/ll_confirm"))
        )
        element.click()

        # 5초 대기
        WebDriverWait(context.driver, 5).until(
            lambda driver: True  # 단순 대기
        )
    except TimeoutException:
        print("Timeout occurred while waiting for the confirm button.")
        raise
    except NoSuchElementException:
        print("The confirm button was not found.")
        raise
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        raise

@when('select seller reconnect')
def step_impl(context):
    try:
        # `com.payhere.big:id/btn_reconnect` 요소를 기다리고 클릭
        element = WebDriverWait(context.driver, 10).until(
            EC.presence_of_element_located((By.ID, "com.payhere.big:id/btn_reconnect"))
        )
        element.click()

        # 5초 대기
        WebDriverWait(context.driver, 5).until(
            lambda driver: True  # 단순 대기
        )
        print("Seller reconnect selected successfully.")
    except TimeoutException:
        print("Timeout occurred while waiting for the seller reconnect button.")
        raise
    except NoSuchElementException:
        print("The seller reconnect button was not found.")
        raise
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        raise

@when('click confirm button')
def step_impl(context):
    try:
        # `com.payhere.big:id/confirm` 요소를 기다리고 클릭
        element = WebDriverWait(context.driver, 10).until(
            EC.presence_of_element_located((By.ID, "com.payhere.big:id/confirm"))
        )
        element.click()

        # 5초 대기
        WebDriverWait(context.driver, 5).until(
            lambda driver: True  # 단순 대기
        )
        print("Confirm button clicked successfully.")
    except TimeoutException:
        print("Timeout occurred while waiting for the confirm button.")
        raise
    except NoSuchElementException:
        print("The confirm button was not found.")
        raise
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        raise

@when('verify seller reconnect toast message')
def step_impl(context):
    try:
        # 토스트 메시지가 나타날 때까지 최대 10초 동안 0.1초 단위로 반복 확인
        start_time = time.time()
        toast_message = None

        while time.time() - start_time < 10:
            try:
                # 토스트 메시지를 찾기 시도
                toast_element = context.driver.find_element(By.XPATH, "//android.widget.Toast[1]")
                toast_message = toast_element.text
                if toast_message:
                    break  # 메시지를 찾으면 루프 종료
            except NoSuchElementException:
                pass  # 토스트 메시지가 아직 없으면 루프 계속 진행
            time.sleep(0.1)  # 0.1초 대기

        # 토스트 메시지가 나타나지 않으면 예외 발생
        if not toast_message:
            raise TimeoutException("Toast message did not appear within the timeout period.")

        # 기대 메시지와 비교
        expected_message = "셀러 재연결이 완료되었습니다."
        if toast_message == expected_message:
            print("Toast message verification passed.")
        else:
            print(f"Toast message verification failed. Expected: '{expected_message}', Got: '{toast_message}'")
            raise AssertionError(f"Toast message does not match: {toast_message}")
    except TimeoutException:
        print("Timeout occurred while waiting for the toast message.")
        raise
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        raise

@then('move to home screen')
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