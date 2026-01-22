import time
from behave import given, when, then
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException, WebDriverException
from driver_manager import DriverManager


@given("lunched app terminal6")
def step_lunched_app_terminal6(context):
    try:
        # DriverManager를 사용하여 드라이버 초기화
        manager = DriverManager()
        context.driver = manager.initialize_driver()
        print("App launched successfully.")
        time.sleep(5)  # 앱이 안정적으로 실행될 시간을 확보
    except Exception as e:
        print(f"Failed to launch app: {e}")
        raise


@when("Precondition: 100 are added to the order history3")
def step_click_keypad_100and200_keypad5(context):
    # 키패드로 1,0,0 을 선택
    time.sleep(5)
    context.driver.tap([(130, 400)])
    time.sleep(5)
    context.driver.tap([(370, 966)])
    time.sleep(5)
    context.driver.tap([(370, 966)])

    # + 선택
    time.sleep(5)
    context.driver.tap([(592, 964)])

    # 주문내역 선택
    time.sleep(5)
    context.driver.tap([(644, 125)])


@when("I close the order history")
def step_close_order_history(context):
    # 주문 내역 탭을 닫기
    time.sleep(5)
    context.driver.tap([(646, 112)])

    # 주문내역 선택
    time.sleep(5)
    context.driver.tap([(644, 125)])


@when("I click on the trash icon to clear the order history")
def step_trash_clear(context):
    # Close the order history tab
    time.sleep(5)
    context.driver.tap([(545, 119)])  # Adjust coordinates as needed


@then("the order history message should indicate no items")
def step_impl(context):
    try:
        # 지정된 ID 경로에서 텍스트를 가져옴
        text_view = context.driver.find_element(By.ID, "com.payhere.cat:id/d1")
        text = text_view.text.strip()  # 공백을 제거하여 텍스트 확인

        # 텍스트가 예상대로 "주문 상품이 없습니다."인지 확인
        if text == "주문 상품이 없습니다.":
            print(
                "PASS: The message correctly indicates no items in the order history."
            )
        else:
            raise AssertionError(f"FAIL: Unexpected text found: '{text}'")
    except NoSuchElementException:
        raise AssertionError(
            "FAIL: The specified element with ID 'com.payhere.cat:id/d1' was not found."
        )
    except WebDriverException as e:
        raise AssertionError(
            f"FAIL: An error occurred while checking the order history message: {e}"
        )
    finally:
        # 주문 내역 탭을 닫기
        time.sleep(5)
        context.driver.tap([(646, 112)])
