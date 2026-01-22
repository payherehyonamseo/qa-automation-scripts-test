import time
from behave import given, when, then
from selenium.webdriver.common.by import By
import re
from driver_manager import DriverManager

@given("lunched app terminal")
def step_lunched_app_terminal(context):
    try:
        # DriverManager를 사용하여 드라이버 초기화
        manager = DriverManager()
        context.driver = manager.initialize_driver()
        print("App launched successfully.")
        time.sleep(5)  # 앱이 안정적으로 실행될 시간을 확보
    except Exception as e:
        print(f"Failed to launch app: {e}")
        raise

@then("The TextView should display '셀러 연결'")
def step_verify_textview_displays_seller_connected(context):
    time.sleep(5)
    try:
        # TextView 요소 찾기
        text_view_element = context.driver.find_element(
            By.XPATH, "//androidx.viewpager.widget.ViewPager//android.widget.TextView"
        )
        text_content = text_view_element.text

        # 텍스트가 '셀러 연결'인지 확인
        assert (
            text_content == "셀러 연결"
        ), f"Expected text to be '셀러 연결', but got '{text_content}'"
        print("TextView displays '셀러 연결'. Test PASSED.")

    except NoSuchElementException:
        raise AssertionError("TextView element not found.")
    except WebDriverException as e:
        print(f"An error occurred while verifying the TextView: {e}")


@when("click to keypad sequence")
def step_click_keypad_sequence(context):
    # '1' 클릭
    time.sleep(5)
    context.driver.tap([(130, 400)])

    # 첫 번째 '0' 클릭
    time.sleep(5)
    context.driver.tap([(370, 966)])

    # 두 번째 '0' 클릭
    time.sleep(5)
    context.driver.tap([(370, 966)])


@when("I retrieve and compare numbers from EditText and TextView")
def step_retrieve_and_compare_numbers(context):
    time.sleep(3)  # 짧은 대기
    driver = context.driver

    # 요소 찾기
    edit_text = driver.find_element(
        By.XPATH, "//android.view.ViewGroup[2]/android.widget.EditText"
    )
    text_view = driver.find_element(
        By.XPATH, "//android.view.ViewGroup[3]/android.widget.TextView"
    )

    # 숫자 추출 함수
    def extract_number(text):
        match = re.search(r"\d+", text)
        return int(match.group()) if match else None

    # 요소에서 숫자 추출
    edit_text_number = extract_number(edit_text.text)
    text_view_number = extract_number(text_view.text)

    # 비교 및 검증
    assert edit_text_number == text_view_number, "Numbers do not match"
    print("Assertion passed: Numbers match")


@when("click to '+'")
def step_click_plus(context):
    # '+' 클릭
    time.sleep(5)
    context.driver.tap([(590, 960)])


@when("I check the value of TextView")
def step_check_textview_value(context):
    time.sleep(5)
    driver = context.driver

    # 요소 찾기
    text_view = driver.find_element(By.ID, "com.payhere.cat:id/cart_count")

    # 텍스트가 '1'인지 확인
    text_value = text_view.text.strip()
    context.text_view_value = text_value  # 이후 검증을 위해 값 저장


@then("the value should be 1")
def step_verify_value(context):
    assert (
        context.text_view_value == "1"
    ), f"Expected '1', but got '{context.text_view_value}'"
    print("Test passed: TextView value is '1'")


@when("click to cancel")
def step_click_keypad_cancel(context):
    # '1' 클릭
    time.sleep(5)
    context.driver.tap([(130, 400)])

    # 첫 번째 '0' 클릭
    time.sleep(5)
    context.driver.tap([(370, 966)])

    # 두 번째 '0' 클릭
    time.sleep(5)
    context.driver.tap([(370, 966)])

    # 세 번째 'C' 클릭
    time.sleep(5)
    context.driver.tap([(138, 960)])


@when('I retrieve and compare numbers from "EditText and "TextView2"')
def step_cancel(context):
    time.sleep(3)  # 짧은 대기
    driver = context.driver

    # 요소 찾기
    edit_text = driver.find_element(
        By.XPATH, "//android.view.ViewGroup[2]/android.widget.EditText"
    )
    text_view = driver.find_element(
        By.XPATH, "//android.view.ViewGroup[3]/android.widget.TextView"
    )

    # 숫자 추출 함수
    def extract_number(text):
        match = re.search(r"\d+", text)
        return int(match.group()) if match else 0  # 숫자가 없을 경우 0 반환

    # 요소에서 숫자 추출
    edit_text_number = extract_number(edit_text.text)
    text_view_number = extract_number(text_view.text)

    # 비교 및 검증
    assert (
        edit_text_number == 0
    ), f"Expected EditText number to be 0, but got {edit_text_number}"
    assert (
        text_view_number == 100
    ), f"Expected TextView number to be 100, but got {text_view_number}"
    print("Assertion passed: EditText number is 0 and TextView number is 100")


@then("I close the app")
def step_close_app(context):
    time.sleep(3)  # 짧은 대기
    context.driver.quit()
