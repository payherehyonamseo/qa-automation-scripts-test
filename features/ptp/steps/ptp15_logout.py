import time
from behave import given, when, then
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException, WebDriverException
from driver_manager import DriverManager


@given("lunched app terminal15")
def step_lunched_app_terminal15(context):
    try:
        # DriverManager를 사용하여 드라이버 초기화
        manager = DriverManager()
        context.driver = manager.initialize_driver()
        print("App launched successfully.")
        time.sleep(5)  # 앱이 안정적으로 실행될 시간을 확보
    except Exception as e:
        print(f"Failed to launch app: {e}")
        raise


@when("click on the 'more' tab4")
def step_click_more_tab4(context):
    time.sleep(5)  # 화면 로딩을 위한 대기 시간 설정
    try:
        # '더보기' 아이콘을 XPath를 사용하여 찾고 클릭
        more_icon = context.driver.find_element(
            By.XPATH,
            '//android.widget.LinearLayout[@content-desc="더보기"]/android.widget.ImageView',
        )
        more_icon.click()
        print("PASS: '더보기' 아이콘 클릭 성공.")
    except NoSuchElementException:
        print("FAIL: '더보기' 아이콘을 찾을 수 없음.")
    except WebDriverException as e:
        print(f"아이콘 클릭 중 오류 발생: {e}")


@when("select logout button")
def step_select_logout_button(context):
    time.sleep(10)  # 화면 로딩을 위한 대기 시간 설정
    try:
        # RecyclerView 내 로그아웃 버튼(7번째 항목)을 XPath로 찾아 클릭
        logout_button = context.driver.find_element(
            By.XPATH,
            "//androidx.recyclerview.widget.RecyclerView/android.view.ViewGroup[7]",
        )
        logout_button.click()
        print("PASS: 로그아웃 버튼을 선택했습니다.")
    except NoSuchElementException:
        print("FAIL: 로그아웃 버튼을 찾을 수 없습니다.")
    except WebDriverException as e:
        print(f"로그아웃 버튼 선택 중 오류 발생: {e}")


@when("click on the confirm button2")
def step_click_confirm_button2(context):
    time.sleep(10)  # 화면 로딩을 위한 대기 시간 설정
    try:
        # Tap on the specified coordinates to select the 'Add Product' button
        context.driver.tap([(523, 841)])
    except Exception as e:
        # Print an error message if tapping fails
        print(f"An error occurred while trying to tap on the 'Add Product' button: {e}")


@when("check for '바로 시작하기' text and verify presence")
def step_check_for_start_text(context):
    time.sleep(10)  # 화면 로딩을 위한 대기 시간 설정
    try:
        # '바로 시작하기' 텍스트가 포함된 요소 찾기
        start_text_element = context.driver.find_element(
            By.XPATH, "//*[contains(@text, '바로 시작하기')]"
        )

        # 텍스트가 있으면 PASS 출력
        if start_text_element.is_displayed():
            print("PASS: '바로 시작하기' 텍스트가 화면에 표시되었습니다.")
        else:
            print("FAIL: '바로 시작하기' 텍스트가 화면에 표시되지 않았습니다.")

    except NoSuchElementException:
        print("FAIL: '바로 시작하기' 텍스트를 찾을 수 없습니다.")
    except WebDriverException as e:
        print(f"오류 발생: {e}")

@then(u'the logout scenario completes successfully')
def step_impl(context):
    try:
        # '바로 시작하기' 텍스트가 있는지 확인
        start_text_element = context.driver.find_element(
            By.XPATH, "//*[contains(@text, '바로 시작하기')]"
        )

        # 텍스트가 화면에 표시되었는지 확인
        if start_text_element.is_displayed():
            print("PASS: 로그아웃 시나리오가 성공적으로 완료되었습니다.")
        else:
            raise AssertionError("FAIL: '바로 시작하기' 텍스트가 화면에 표시되지 않았습니다.")
    except NoSuchElementException:
        raise AssertionError("FAIL: '바로 시작하기' 텍스트를 찾을 수 없습니다.")
    except WebDriverException as e:
        raise AssertionError(f"오류 발생: {e}")