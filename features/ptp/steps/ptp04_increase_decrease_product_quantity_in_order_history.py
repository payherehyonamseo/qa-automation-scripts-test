import time
from behave import given, when, then
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException, WebDriverException
from driver_manager import DriverManager


@given("lunched app terminal4")
def step_lunched_app_terminal4(context):
    try:
        # DriverManager를 사용하여 드라이버 초기화
        manager = DriverManager()
        context.driver = manager.initialize_driver()
        print("App launched successfully.")
        time.sleep(5)  # 앱이 안정적으로 실행될 시간을 확보
    except Exception as e:
        print(f"Failed to launch app: {e}")
        raise


@when("Precondition: 100 and 200 are added to the order history")
def step_click_keypad_100and200_keypad2(context):
    # 키패드로 1,0,0 을 선택
    time.sleep(5)
    context.driver.tap([(130, 400)])
    time.sleep(5)
    context.driver.tap([(370, 966)])
    time.sleep(5)
    context.driver.tap([(370, 966)])
    # + 버튼 선택
    time.sleep(5)
    context.driver.tap([(590, 960)])
    # 키패드로 2,0,0 을 선택
    time.sleep(5)
    context.driver.tap([(360, 384)])
    time.sleep(5)
    context.driver.tap([(370, 966)])
    time.sleep(5)
    context.driver.tap([(370, 966)])
    # + 버튼 선택
    time.sleep(5)
    context.driver.tap([(590, 960)])


@when("Enter the order history tab")
def step_enter_order_history_tab(context):
    # x 버튼 선택
    time.sleep(5)
    context.driver.tap([(646, 127)])


@when("Selecting an order item activates the area")
def step_select_order_item_and_activate_area(context):
    # 상품선택
    time.sleep(5)
    context.driver.tap([(285, 263)])


@when("click the '+' button to increase the total amount")
def step_click_and_increase_total_amount(context):
    time.sleep(5)
    # Appium 드라이버가 초기화되었는지 확인
    if context.driver is None:
        raise AttributeError(
            "Driver is not initialized. Check Appium server and device connection."
        )

    try:
        # 현재 총 금액(total_amount) 값을 가져와 context에 저장
        total_amount_element = context.driver.find_element(
            By.ID, "com.payhere.cat:id/total_amount"
        )
        context.initial_amount = int(total_amount_element.text)
        print(f"Initial total amount: {context.initial_amount}")

        # '+' 버튼 클릭 시뮬레이션 (좌표: 618, 372)
        context.driver.tap([(618, 372)])
        time.sleep(5)  # 금액 업데이트 대기

    except NoSuchElementException:
        raise AssertionError("Total amount element not found.")
    except WebDriverException as e:
        print(f"An error occurred while clicking the '+' button: {e}")


@then("The total amount should be 200")
def step_verify_amount_is_200(context):
    time.sleep(5)
    try:
        # 클릭 후 total_amount 값을 다시 가져옵니다.
        total_amount_element = context.driver.find_element(
            By.ID, "com.payhere.cat:id/total_amount"
        )
        updated_amount = int(total_amount_element.text)
        print(f"Updated total amount: {updated_amount}")

        # 금액이 정확히 200인지 검증
        assert (
            updated_amount == 200
        ), f"Expected total amount to be 200, but got {updated_amount}."

    except NoSuchElementException:
        raise AssertionError("Total amount element not found after clicking.")
    except WebDriverException as e:
        print(f"An error occurred while verifying the total amount: {e}")


@when("click the '-' button to decrease the total amount")
def step_click_and_decrease_total_amount(context):
    time.sleep(5)
    # Appium 드라이버가 초기화되었는지 확인
    if context.driver is None:
        raise AttributeError(
            "Driver is not initialized. Check Appium server and device connection."
        )

    try:
        # 현재 총 금액(total_amount) 값을 가져와 context에 저장
        total_amount_element = context.driver.find_element(
            By.ID, "com.payhere.cat:id/total_amount"
        )
        context.initial_amount = int(total_amount_element.text)
        print(f"Initial total amount: {context.initial_amount}")

        # '-' 버튼 클릭 시뮬레이션 (좌표: 108, 372)
        context.driver.tap([(108, 372)])
        time.sleep(5)  # 금액 업데이트 대기

    except NoSuchElementException:
        raise AssertionError("Total amount or minus button element not found.")
    except WebDriverException as e:
        print(f"An error occurred while clicking the '-' button: {e}")


@then("The total amount should be 100")
def step_verify_amount_is_100(context):
    time.sleep(5)
    try:
        # 클릭 후 total_amount 값을 다시 가져옵니다.
        total_amount_element = context.driver.find_element(
            By.ID, "com.payhere.cat:id/total_amount"
        )
        updated_amount = int(total_amount_element.text)
        print(f"Updated total amount: {updated_amount}")

        # 금액이 정확히 100인지 검증
        assert (
            updated_amount == 100
        ), f"Expected total amount to be 100, but got {updated_amount}."

    except NoSuchElementException:
        raise AssertionError("Total amount element not found after clicking.")
    except WebDriverException as e:
        print(f"An error occurred while verifying the total amount: {e}")
