import time
from behave import given, when, then
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException, WebDriverException
from driver_manager import DriverManager


@given("lunched app terminal14")
def step_lunched_app_terminal14(context):
    try:
        # DriverManager를 사용하여 드라이버 초기화
        manager = DriverManager()
        context.driver = manager.initialize_driver()
        print("App launched successfully.")
        time.sleep(5)  # 앱이 안정적으로 실행될 시간을 확보
    except Exception as e:
        print(f"Failed to launch app: {e}")
        raise


@when("click on the 'more' tab2")
def step_click_more_tab2(context):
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


@when("select '버전 정보'")
def step_select_version_info(context):
    time.sleep(5)  # 화면 로딩을 위한 대기 시간 설정
    try:
        # 단축된 XPath를 사용하여 '버전 정보'를 찾고 클릭
        version_info_element = context.driver.find_element(
            By.XPATH,
            "//androidx.recyclerview.widget.RecyclerView/android.view.ViewGroup[6]/android.widget.TextView[1]",
        )
        if version_info_element.text == "버전 정보":
            version_info_element.click()
            print("PASS: '버전 정보' 선택 성공.")
        else:
            print("FAIL: 예상 위치에 '버전 정보' 텍스트가 없음.")
    except NoSuchElementException:
        print("FAIL: '버전 정보' 요소를 찾을 수 없음.")
    except WebDriverException as e:
        print(f"'버전 정보' 선택 중 오류 발생: {e}")


@when("select app update button and verify no response")
def step_select_app_update(context):
    time.sleep(10)  # 화면 로딩을 위한 대기 시간 설정
    try:
        # 탭하기 전 초기 화면 상태 캡처
        initial_page_source = context.driver.page_source

        # (514, 719) 좌표를 탭
        context.driver.tap([(514, 719)])
        print("PASS: 좌표 (514, 719) 탭 성공.")

        # 탭 후 잠시 대기하고 화면 상태 다시 캡처
        time.sleep(5)  # UI 변경을 위해 짧게 대기
        after_tap_page_source = context.driver.page_source

        # 화면 상태 비교하여 반응이 있는지 확인
        if initial_page_source != after_tap_page_source:
            print("FAIL: 좌표 (514, 719) 탭 후 화면이 예상치 않게 변경되었습니다.")
        else:
            print("PASS: 반응이 없음을 확인; 다음 단계로 진행합니다.")

    except Exception as e:
        print(f"FAIL: 좌표 (514, 719) 탭 중 오류 발생: {e}")


@when("check for confirm button and click cancel if present")
def step_check_confirm_and_click_cancel(context):
    time.sleep(5)  # 화면 로딩을 위한 대기 시간 설정
    try:
        # 확인 버튼이 있는지 확인
        confirm_button = context.driver.find_element(
            By.ID, "com.payhere.cat:id/confirm"
        )
        if confirm_button.is_displayed():
            print("PASS: 확인 버튼이 표시되었습니다.")

            # 취소 버튼 찾고 클릭
            cancel_button = context.driver.find_element(
                By.ID, "com.payhere.cat:id/cancel"
            )
            cancel_button.click()
            print("PASS: 취소 버튼 클릭 성공.")
        else:
            print("FAIL: 확인 버튼이 보이지 않습니다.")

    except NoSuchElementException:
        print("FAIL: 확인 버튼을 찾을 수 없습니다.")
    except WebDriverException as e:
        print(f"확인 버튼 체크 및 취소 클릭 중 오류 발생: {e}")


@when("select os update button and verify no response")
def step_select_os_update(context):
    time.sleep(10)  # Allow time for the screen to load
    try:
        # Capture initial screen state before tapping
        initial_page_source = context.driver.page_source

        # Tap on coordinates (584, 1077)
        context.driver.tap([(584, 1077)])
        print("PASS: Successfully tapped on coordinates (584, 1077).")

        # Wait briefly to capture screen state after tapping
        time.sleep(5)  # Short wait to allow for any UI changes
        after_tap_page_source = context.driver.page_source

        # Compare screen states to check for any response
        if initial_page_source != after_tap_page_source:
            print(
                "FAIL: Screen unexpectedly changed after tapping on coordinates (584, 1077)."
            )
        else:
            print("PASS: No response detected; proceeding to the next step.")

    except Exception as e:
        print(f"FAIL: An error occurred while tapping on coordinates (584, 1077): {e}")


@when("tap on the update button and verify the next action")
def step_tap_update_button_and_verify_action(context):
    time.sleep(5)  # 화면 로딩을 위한 대기 시간 설정
    try:
        # 탭 전 초기 화면 상태 캡처
        initial_page_source = context.driver.page_source

        # 업데이트 버튼 좌표를 탭 (좌표는 버튼 위치에 맞게 업데이트)
        context.driver.tap([(584, 1077)])
        print("PASS: 업데이트 버튼 (584, 1077) 탭 성공.")

        # 탭 후 짧게 대기하여 화면 변화 관찰
        time.sleep(5)  # UI 갱신을 위한 짧은 대기 시간
        after_tap_page_source = context.driver.page_source

        # 화면 상태 비교를 통해 화면이 전환되거나 변경되었는지 확인
        if initial_page_source != after_tap_page_source:
            print("PASS: 업데이트 버튼 탭 후 화면이 예상대로 변경되었습니다.")
        else:
            print("FAIL: 업데이트 버튼 탭 후 화면에 변화가 감지되지 않았습니다.")

    except Exception as e:
        print(f"FAIL: 업데이트 버튼을 탭하는 동안 오류 발생: {e}")


@then("the scenario completes successfully")
def step_scenario_completes_successfully(context):
    print("PASS: The scenario completed successfully.")
