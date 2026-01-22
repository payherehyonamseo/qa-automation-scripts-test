import time
from behave import given, when, then
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException, WebDriverException
from driver_manager import DriverManager


@given("lunched app terminal5")
def step_lunched_app_terminal5(context):
    try:
        # DriverManager를 사용하여 드라이버 초기화
        manager = DriverManager()
        context.driver = manager.initialize_driver()
        print("App launched successfully.")
        time.sleep(5)  # 앱이 안정적으로 실행될 시간을 확보
    except Exception as e:
        print(f"Failed to launch app: {e}")
        raise


@when("Precondition: 100 are added to the order history2")
def step_click_keypad_100and200_keypad4(context):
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

    # 주문내역탭 선택
    time.sleep(5)
    context.driver.tap([(644, 125)])

    # 상품 선택
    time.sleep(5)
    context.driver.tap([(285, 263)])

    # 텍스트 수정
    time.sleep(5)
    context.driver.tap([(362, 373)])


@when("Delete ‘1’ in the quantity field and enter ‘99’")
def step_edit_text(context):
    # 삭제 버튼 선택
    time.sleep(5)
    context.driver.tap([(656, 1263)])
    # 9 선택
    time.sleep(5)
    context.driver.tap([(416, 1266)])
    # 9 선택
    time.sleep(5)
    context.driver.tap([(416, 1266)])


@when("set the quantity field to 99")
def step_set_quantity_to_99(context):
    try:
        # EditText 요소 찾기 및 값 설정
        quantity_field = context.driver.find_element(
            By.XPATH,
            "//androidx.recyclerview.widget.RecyclerView//android.widget.LinearLayout[2]/android.widget.EditText",
        )
        quantity_field.clear()
        quantity_field.send_keys("99")
        print("Quantity field set to 99.")
        time.sleep(2)
    except NoSuchElementException:
        raise AssertionError("Quantity EditText element not found.")
    except WebDriverException as e:
        print(f"An error occurred while setting the quantity: {e}")


@then("The TextView should display 9900")
def step_verify_textview_display_9900(context):
    time.sleep(5)
    try:
        # TextView 요소 찾기 및 값 검증
        total_amount_field = context.driver.find_element(
            By.XPATH,
            "//androidx.recyclerview.widget.RecyclerView//android.widget.TextView[2]",
        )
        total_amount = total_amount_field.text.replace(",", "")  # 쉼표 제거
        assert (
            total_amount == "9900"
        ), f"Expected total amount to be 9900, but got {total_amount}."
        print("TextView displays 9900. Test PASSED.")
    except NoSuchElementException:
        raise AssertionError("Total amount TextView element not found.")
    except WebDriverException as e:
        print(f"An error occurred while verifying the total amount: {e}")
    # 상태 종료
    time.sleep(5)
    context.driver.tap([(333, 738)])
