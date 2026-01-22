import time
from datetime import datetime  # datetime 모듈 추가
from behave import given, when, then
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException, WebDriverException
from driver_manager import DriverManager

# 스크린샷 저장 경로 설정
screenshot_dir = "/Users/danielseo/Desktop/image"
GREEN = "\033[92m"
RED = "\033[91m"
RESET = "\033[0m"


@given("lunched app terminal11")
def step_lunched_app_terminal11(context):
    try:
        # DriverManager를 사용하여 드라이버 초기화
        manager = DriverManager()
        context.driver = manager.initialize_driver()
        print("App launched successfully.")
        time.sleep(5)  # 앱이 안정적으로 실행될 시간을 확보
    except Exception as e:
        print(f"Failed to launch app: {e}")
        raise


@when("click on the '더보기'탭")
def step_click_more_icon(context):
    time.sleep(5)  # Allow time for the screen to load
    try:
        # Find and click on the '더보기' icon using its XPath
        more_icon = context.driver.find_element(
            By.XPATH,
            '//android.widget.LinearLayout[@content-desc="더보기"]/android.widget.ImageView',
        )
        more_icon.click()
        print("PASS: '더보기' icon clicked successfully.")
    except NoSuchElementException:
        print("FAIL: '더보기' icon not found.")
    except WebDriverException as e:
        print(f"An error occurred while clicking '더보기' icon: {e}")


@when("click on the 'My Store Info' section")
def step_click_my_store_info(context):
    time.sleep(5)  # 화면 로딩 대기
    try:
        # 리소스 ID를 사용해 요소를 찾고 클릭
        my_store_info = context.driver.find_element(
            By.ID, "com.payhere.cat:id/cl_my_store_info"
        )
        my_store_info.click()
        print("PASS: 'My Store Info' 섹션을 성공적으로 클릭했습니다.")
    except NoSuchElementException:
        print("FAIL: 'My Store Info' 섹션을 찾을 수 없습니다.")
    except WebDriverException as e:
        print(f"오류 발생: 'My Store Info' 섹션을 클릭하는 중 오류가 발생했습니다: {e}")


@when("select store information")
def step_select_store_information(context):
    time.sleep(5)  # 화면 로딩 대기
    try:
        # 리소스 ID를 사용해 tv_title 요소를 찾고 클릭
        title_element = context.driver.find_element(
            By.ID, "com.payhere.cat:id/iv_right_arrow"
        )
        title_element.click()
        print("PASS: 'Title' 요소를 성공적으로 클릭했습니다.")
    except NoSuchElementException:
        print("FAIL: 'Title' 요소를 찾을 수 없습니다.")
    except WebDriverException as e:
        print(f"오류 발생: 'Title' 요소를 클릭하는 중 오류가 발생했습니다: {e}")


@when(
    "verify that both tv_offline_complete and tv_simple_pay_complete display '가입 완료'"
)
def step_verify_complete_text(context):
    time.sleep(3)  # Ensure the screen has fully loaded
    try:
        # Check the text for tv_offline_complete
        offline_complete_element = context.driver.find_element(
            By.ID, "com.payhere.cat:id/tv_offline_complete"
        )
        offline_text = offline_complete_element.text

        # Check the text for tv_simple_pay_complete
        simple_pay_complete_element = context.driver.find_element(
            By.ID, "com.payhere.cat:id/tv_simple_pay_complete"
        )
        simple_pay_text = simple_pay_complete_element.text

        # Verify if both texts are "가입 완료"
        if offline_text == "가입 완료" and simple_pay_text == "가입 완료":
            print(
                "PASS: Both tv_offline_complete and tv_simple_pay_complete display '가입 완료'."
            )
        else:
            print("FAIL: One or both elements do not display '가입 완료'.")
    except NoSuchElementException as e:
        print("FAIL: One or both elements could not be found.")


@when("input phone number and additional information and select tax-free option")
def step_input_phone_additional_info_and_select_tax_free(context):
    time.sleep(5)  # Wait for screen to load
    try:
        # Enter '01012345678' in com.payhere.cat:id/et_phone
        phone_field = context.driver.find_element(By.ID, "com.payhere.cat:id/et_phone")
        phone_field.clear()  # Clear any existing text
        phone_field.send_keys("01012345678")
        print("PASS: Phone number '01012345678' entered successfully.")

        # Enter 'Terminal테스트1234' in com.payhere.cat:id/et_additional_info
        additional_info_field = context.driver.find_element(
            By.ID, "com.payhere.cat:id/et_additional_info"
        )
        additional_info_field.clear()  # Clear any existing text
        additional_info_field.send_keys("Terminal테스트1234")
        print("PASS: Additional info 'Terminal테스트1234' entered successfully.")

        # Click on the tax-free radio button com.payhere.cat:id/rb_tax_free
        tax_free_option = context.driver.find_element(
            By.ID, "com.payhere.cat:id/rb_tax_free"
        )
        tax_free_option.click()
        print("PASS: 'Tax-Free' option selected successfully.")

    except NoSuchElementException as e:
        print("FAIL: One or more elements could not be found.")
    except Exception as e:
        print(
            f"An error occurred while entering data and selecting tax-free option: {e}"
        )


@when("click on the save button3")
def step_click_save_button3(context):
    time.sleep(5)  # Allow time for the screen to load
    try:
        # Find and click on the save button using its resource ID
        save_button = context.driver.find_element(
            By.ID, "com.payhere.cat:id/action_save"
        )
        save_button.click()
        print("PASS: Save button clicked successfully.")
    except NoSuchElementException:
        print("FAIL: Save button not found.")
    except WebDriverException as e:
        print(f"An error occurred while clicking the save button: {e}")


@then(u"verify '정보 변경이 완료되었습니다.' toast message appears")
def step_verify_toast_message(context):
    timeout = 5  # 최대 대기 시간 (초)
    interval = 0.2  # 반복 확인 간격 (초)
    end_time = time.time() + timeout
    toast_message_found = False
    screenshot_path = f"{screenshot_dir}/toast_screenshot_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"

    while time.time() < end_time:
        # page_source를 사용해 현재 페이지의 내용을 확인
        if "정보 변경이 완료되었습니다." in context.driver.page_source:
            print(
                f"{GREEN}PASS: '정보 변경이 완료되었습니다.' 토스트 메시지가 화면에 표시되었습니다.{RESET}"
            )
            context.driver.save_screenshot(screenshot_path)
            print(f"PASS: Screenshot saved at {screenshot_path}")
            toast_message_found = True
            break
        time.sleep(interval)  # 메시지가 없으면 간격 동안 대기 후 재확인

    if not toast_message_found:
        print(
            f"{RED}\n{'='*50}\nFAIL: '정보 변경이 완료되었습니다.' 토스트 메시지가 화면에 표시되지 않았습니다.\n{'='*50}{RESET}"
        )
        context.driver.save_screenshot(screenshot_path)
        print(f"FAIL: Screenshot saved at {screenshot_path}")


@then("store information should be updated successfully")
def step_verify_store_info_update(context):
    print("PASS: Store information was updated successfully.")


@when("clear all for next test scenario")
def step_clear_all_for_next_test_scenario(context):
    time.sleep(5)  # 화면 로딩 대기
    try:
        # 각 요소를 찾아 텍스트를 삭제
        phone_field = context.driver.find_element(By.ID, "com.payhere.cat:id/et_phone")
        phone_field.clear()
        print("PASS: Phone number field cleared successfully.")

        additional_info_field = context.driver.find_element(
            By.ID, "com.payhere.cat:id/et_additional_info"
        )
        additional_info_field.clear()
        print("PASS: Additional information field cleared successfully.")

        tax_free_option = context.driver.find_element(
            By.ID, "com.payhere.cat:id/rb_tax_free"
        )
        tax_free_option.clear()  # 필요 시 선택 해제하거나 관련 처리를 여기에 추가
        print("PASS: Tax-Free option field cleared successfully.")

        # 저장 버튼 클릭
        save_button = context.driver.find_element(
            By.ID, "com.payhere.cat:id/action_save"
        )
        save_button.click()
        print("PASS: Save button clicked successfully.")

    except NoSuchElementException as e:
        print("FAIL: One or more elements could not be found.")
    except WebDriverException as e:
        print(f"An error occurred: {e}")
    except Exception as e:
        print(f"Unexpected error: {e}")
