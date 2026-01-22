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


@given("lunched app terminal12")
def step_lunched_app_terminal12(context):
    try:
        # DriverManager를 사용하여 드라이버 초기화
        manager = DriverManager()
        context.driver = manager.initialize_driver()
        print("App launched successfully.")
        time.sleep(5)  # 앱이 안정적으로 실행될 시간을 확보
    except Exception as e:
        print(f"Failed to launch app: {e}")
        raise


@when("click on the 'more' tab")
def step_click_more_tab(context):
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


@when("Business Opening and Closing")
def step_find_and_click_business_hours(context):
    time.sleep(5)  # Allow time for the screen to load
    try:
        # Locate the TextView containing '영업 시작/마감' within the RecyclerView
        business_hours_element = context.driver.find_element(
            By.XPATH,
            "//androidx.recyclerview.widget.RecyclerView/android.view.ViewGroup[1]/android.widget.TextView",
        )

        # Check if the element's text is '영업 시작/마감' and click if it matches
        if business_hours_element.text == "영업 시작/마감":
            business_hours_element.click()
            print("PASS: '영업 시작/마감' item clicked successfully.")
        else:
            print("FAIL: '영업 시작/마감' item not found in the expected position.")

    except NoSuchElementException:
        print("FAIL: Element with text '영업 시작/마감' not found.")
    except WebDriverException as e:
        print(f"An error occurred while trying to click '영업 시작/마감': {e}")


@when("click on the business closing button")
def step_click_business_closing_button(context):
    time.sleep(5)  # Allow time for the screen to load
    try:
        # Find and click on the operation open button using its resource ID
        business_closing_button = context.driver.find_element(
            By.ID, "com.payhere.cat:id/operation_open_btn"
        )
        business_closing_button.click()
        print("PASS: Business closing button clicked successfully.")
    except NoSuchElementException:
        print("FAIL: Business closing button not found.")
    except WebDriverException as e:
        print(f"An error occurred while clicking the business closing button: {e}")


@when("select the product_tab5")
def step_select_product_tab5(context):
    time.sleep(5)  # 화면 로딩 대기
    try:
        # XPath가 //android.widget.LinearLayout[@content-desc="상품"]/android.widget.ImageView인 요소 찾기
        product_image = context.driver.find_element(
            By.XPATH,
            '//android.widget.LinearLayout[@content-desc="상품"]/android.widget.ImageView',
        )

        # 요소 클릭
        product_image.click()
        print("PASS: Product image clicked successfully.")
    except NoSuchElementException:
        print("FAIL: Product image not found.")
    except WebDriverException as e:
        print(f"An error occurred: {e}")


@when("select an arbitrary product")
def step_select_product(context):
    time.sleep(5)  # Allow time for the screen to load
    try:
        # Perform a tap on the coordinates (189, 542)
        context.driver.tap([(189, 542)])
        print("PASS: Successfully tapped on the specified coordinates (189, 542).")
    except Exception as e:
        print(f"An error occurred while tapping on the coordinates: {e}")


@when("select the payment button")
def step_select_payment_button(context):
    time.sleep(5)  # Allow time for the screen to load
    try:
        # Find and click on the payment button using its shortened XPath
        payment_button = context.driver.find_element(
            By.XPATH,
            "//androidx.viewpager.widget.ViewPager/android.view.ViewGroup/android.widget.RelativeLayout/android.widget.TextView",
        )
        payment_button.click()
        print("PASS: Payment button clicked successfully.")
    except NoSuchElementException:
        print("FAIL: Payment button not found.")
    except WebDriverException as e:
        print(f"An error occurred while clicking the payment button: {e}")


@when("select the business opening button")
def step_select_business_opening_button(context):
    time.sleep(5)  # Allow time for the screen to load
    try:
        # Find and click on the TextView using its shortened XPath
        specific_textview = context.driver.find_element(
            By.XPATH, "//android.view.ViewGroup[3]/android.widget.TextView"
        )
        specific_textview.click()
        print("PASS: Specific TextView clicked successfully.")
    except NoSuchElementException:
        print("FAIL: Specific TextView not found.")
    except WebDriverException as e:
        print(f"An error occurred while clicking the specific TextView: {e}")


from datetime import datetime
import time

@then(u"verify '영업이 시작되었습니다.' toast message appears")
def step_verify_toast_message(context):
    """
    Verify that the toast message '영업이 시작되었습니다.' appears on the screen.
    """
    timeout = 5  # 최대 대기 시간 (초)
    interval = 0.1  # 반복 확인 간격 (초)
    end_time = time.time() + timeout
    toast_message_found = False

    # 스크린샷 저장 경로 설정
    screenshot_path = f"{screenshot_dir}/toast_screenshot_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"

    while time.time() < end_time:
        try:
            # page_source를 사용해 토스트 메시지 확인
            if "영업이 시작되었습니다." in context.driver.page_source:
                print(
                    f"{GREEN}PASS: '영업이 시작되었습니다.' 토스트 메시지가 화면에 표시되었습니다.{RESET}"
                )
                context.driver.save_screenshot(screenshot_path)
                print(f"PASS: Screenshot saved at {screenshot_path}")
                toast_message_found = True
                break
            time.sleep(interval)  # 메시지가 없으면 간격 동안 대기 후 재확인

        except Exception as e:
            print(f"Unexpected error while checking toast message: {e}")

    if not toast_message_found:
        print(
            f"{RED}\n{'='*50}\nFAIL: '영업이 시작되었습니다.' 토스트 메시지가 화면에 표시되지 않았습니다.\n{'='*50}{RESET}"
        )
        context.driver.save_screenshot(screenshot_path)
        print(f"FAIL: Screenshot saved at {screenshot_path}")
