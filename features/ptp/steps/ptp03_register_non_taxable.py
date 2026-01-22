import time
from behave import given, when, then
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException
from driver_manager import DriverManager


@given("lunched app terminal3")
def step_lunched_app_terminal3(context):
    try:
        # DriverManager를 사용하여 드라이버 초기화
        manager = DriverManager()
        context.driver = manager.initialize_driver()
        print("App launched successfully.")
        time.sleep(5)  # 앱이 안정적으로 실행될 시간을 확보
    except Exception as e:
        print(f"Failed to launch app: {e}")
        raise


@when("I select the checkbox")
def step_select_checkbox(context):
    try:
        # resource-id를 사용하여 체크박스를 찾습니다
        checkbox = context.driver.find_element(By.ID, "com.payhere.cat:id/cb_tax")

        # 체크박스를 클릭하여 선택합니다
        checkbox.click()
        print("Checkbox clicked.")
    except Exception as e:
        # 체크박스를 찾거나 클릭하는 데 실패한 경우 예외 처리
        print(f"An error occurred while clicking the checkbox: {e}")


@when("Change Business Type")
def step_change_business_type(context):
    try:
        # 잠시 대기
        time.sleep(5)

        # XPath를 사용하여 TextView를 찾습니다
        business_type_text = context.driver.find_element(
            By.XPATH, "//android.widget.LinearLayout[2]/android.widget.TextView"
        )

        # TextView를 클릭하여 사업자 유형 변경을 시작합니다
        business_type_text.click()
        print("Business type changed.")
    except Exception as e:
        # 요소를 찾거나 클릭하는 데 실패한 경우 예외 처리
        print(f"An error occurred while changing the business type: {e}")


@when("click '100' on the keypad2")
def step_click_keypad_100_keypad2(context):
    # '1' 클릭
    time.sleep(5)
    context.driver.tap([(130, 400)])

    # 첫 번째 '0' 클릭
    time.sleep(5)
    context.driver.tap([(370, 966)])

    # 두 번째 '0' 클릭
    time.sleep(5)
    context.driver.tap([(370, 966)])


@when("click the payment button2")
def step_click_payment_button2(context):
    time.sleep(5)
    # context.driver가 Appium 드라이버로 초기화되었는지 확인
    element = context.driver.find_element(
        By.XPATH, "//android.view.ViewGroup/android.view.ViewGroup[3]"
    )
    # 지정된 ViewGroup 요소 클릭
    element.click()


@when("click the cash payment button2")
def step_click_cash_payment_button2(context):
    time.sleep(5)
    # context.driver가 Appium 드라이버로 초기화되었는지 확인
    # ScrollView 내의 두 번째 버튼을 XPath로 찾기
    element = context.driver.find_element(
        By.XPATH, "//android.widget.ScrollView//android.widget.Button[2]"
    )
    # 찾은 버튼 클릭
    element.click()


@when("click the complete payment button2")
def step_click_complete_payment_button2(context):
    # 5초 동안 대기
    time.sleep(5)
    # context.driver가 Appium 드라이버로 초기화되었는지 확인
    # 두 번째 ViewGroup의 버튼을 XPath로 찾기
    element = context.driver.find_element(
        By.XPATH, "//android.view.ViewGroup[2]/android.widget.Button"
    )
    # 찾은 버튼 클릭
    element.click()


@then("verify VAT is 0 and pass")
def step_verify_vat_is_zero(context):
    time.sleep(5)
    try:
        # 요소가 존재하는지 확인하고 텍스트가 '0'인지 확인
        element = context.driver.find_element(
            By.XPATH,
            "//android.view.ViewGroup[2]/android.widget.LinearLayout[1]/android.widget.LinearLayout[2]/android.widget.TextView[2]",
        )
        vat_text = element.text
        assert vat_text == "0", f"Expected VAT to be '0', but got '{vat_text}'."
        print("VAT is 0, test passed.")
    except NoSuchElementException:
        # 요소가 존재하지 않으면 테스트 실패
        raise AssertionError("VAT element not found.")
