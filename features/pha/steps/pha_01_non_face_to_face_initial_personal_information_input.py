import time
from behave import given, when, then
from selenium.common.exceptions import WebDriverException
from driver_manager import DriverManager

@given("launched app payhere")
def step_lunched_app_payhere(context):
    """
    Payhere4 앱 실행
    """
    try:
        # DriverManager를 사용하여 드라이버 초기화
        manager = DriverManager()
        context.driver = manager.initialize_driver()
        print("App launched successfully.")
        time.sleep(5)  # 앱이 안정적으로 실행될 시간을 확보
    except Exception as e:
        print(f"Failed to launch app: {e}")
        raise


@when("click the Start button")
def step_click_start_button(context):
    time.sleep(5)  # 대기 시간을 5초로 변경
    try:
        context.driver.tap([(543, 2015)])  # "시작하기" 버튼 위치를 탭
    except WebDriverException as e:
        print(f"버튼 탭 실패: {e}")


@when('tap the coordinate and input the text "서효남"')
def step_tap_and_input_text(context):
    time.sleep(5)  # 대기 시간을 5초로 변경
    try:
        context.driver.tap([(503, 667)])
        time.sleep(5)  # 대기 시간을 5초로 변경

        coordinates = [
            (486, 1617),  # ㅅ
            (755, 1758),  # ㅓ
            (540, 1764),  # ㅎ
            (597, 1613),  # ㅛ
            (230, 1758),  # ㄴ
            (850, 1758),  # ㅏ
            (124, 1758),  # ㅁ
        ]

        for coord in coordinates:
            context.driver.tap([coord])
            time.sleep(5)  # 대기 시간을 5초로 변경
    except WebDriverException as e:
        print(f"좌표 클릭 실패: {e}")


@when("click the confirm button")
def step_click_confirm_button(context):
    time.sleep(5)  # 대기 시간을 5초로 변경
    try:
        # (533, 1201) 좌표 클릭
        context.driver.tap([(533, 1201)])
        time.sleep(5)  # 클릭 후 5초 대기
    except WebDriverException as e:
        print(f"버튼 클릭 실패: {e}")


@when("tap initial coordinate and input Korean National ID Number code")
def step_tap_coordinates_for_pin_input(context):
    time.sleep(5)  # 대기 시간을 5초로 변경
    try:
        context.driver.tap([(282, 855)])
        time.sleep(5)  # 대기 시간을 5초로 변경

        coordinates = [
            (400, 1858),  # 8
            (413, 1519),  # 2
            (150, 1506),  # 1
            (416, 2033),  # 0
            (413, 1519),  # 2
            (671, 1509),  # 3
        ]

        for coord in coordinates:
            context.driver.tap([coord])
            time.sleep(5)  # 대기 시간을 5초로 변경

        context.driver.tap([(620, 859)])
        time.sleep(5)  # 대기 시간을 5초로 변경

        context.driver.tap([(150, 1506)])  # 1
    except WebDriverException as e:
        print(f"좌표 클릭 실패: {e}")


@when("input phone number and save information")
def step_input_phone_number_and_save_information(context):
    time.sleep(5)  # 대기 시간을 5초로 설정
    try:
        # 휴대폰 번호 입력 단계
        initial_coordinates = [
            (258, 1147),  # 통신사
            (117, 1888),  # KT
            (117, 1318),  # 전체 약관 동의
            (775, 1160),  # 휴대폰 번호 입력
        ]

        for coord in initial_coordinates:
            context.driver.tap([coord])
            time.sleep(5)  # 각 클릭 후 5초 대기

        phone_number_coordinates = [
            (413, 2033),  # 0
            (154, 1506),  # 1
            (413, 2033),  # 0
            (409, 1509),  # 2
            (154, 1855),  # 7
            (413, 1855),  # 8
            (413, 2033),  # 0
            (150, 1690),  # 4
            (154, 1855),  # 7
            (406, 1687),  # 5
            (413, 2033),  # 0
        ]

        for coord in phone_number_coordinates:
            context.driver.tap([coord])
            time.sleep(5)  # 각 클릭 후 5초 대기

        # 정보 저장 단계
        context.driver.tap([(832, 1013)])  # 외부 빈공간 클릭
        time.sleep(5)  # 클릭 후 5초 대기

        context.driver.tap([(550, 2049)])  # 확인 버튼
        print("Tapped on both specified coordinates with delay for saving information.")
    except WebDriverException as e:
        print(f"Failed to complete phone number input or save information: {e}")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")


@when("enter OTP from SMS")
def step_enter_otp_from_sms(context):
    time.sleep(10)  # 대기 시간을 5초로 변경
    try:
        context.driver.tap([(409, 674)])  # 인증번호 칸 선택
        time.sleep(10)  # 대기 시간을 5초로 변경
        context.driver.tap([(483, 1345)])  # 키패드에서 불러온 인증번호 선택
        time.sleep(10)  # 대기 시간을 5초로 변경
        context.driver.tap([(557, 1194)])  # 확인 버튼 선택
        print("Tapped on both specified coordinates with delay for OTP entry.")
    except Exception as e:
        print(f"Failed to tap on specified coordinates for OTP: {e}")


@when("create a store")
def step_create_store(context):
    """
    Perform taps to create a store by clicking specified coordinates with delays.
    """
    try:
        # 첫 번째 좌표 클릭
        context.driver.tap([(506, 832)])
        print("Tapped on coordinates (506, 832)")
        time.sleep(5)  # 5초 대기

        # 순차적으로 좌표 클릭
        coordinates = [
            (228, 1912),  # ㅋ
            (651, 1905),  # ㅠ
            (339, 1754),  # ㅇ
            (1013, 1610),  # ㅔ
            (339, 1754),  # ㅇ
            (959, 1758),  # ㅣ
            (335, 1908),  # ㅌ
            (959, 1758),  # ㅣ
            (127, 1758),  # ㅁ
        ]

        for coord in coordinates:
            context.driver.tap([coord])
            print(f"Tapped on coordinates {coord}")
            time.sleep(5)  # 각 클릭 후 5초 대기

        # 마지막 대기
        print("Waiting for 5 seconds after the sequence.")
        time.sleep(5)

        # 마지막 좌표 클릭
        context.driver.tap([(527, 1197)])
        print("Tapped on coordinates (527, 1197)")
        time.sleep(5)  # 5초 대기

    except WebDriverException as e:
        print(f"Error during store creation process: {e}")


@then("select a non-member-store")
def step_select_non_member_store(context):
    """
    Select a non-member store by tapping specific coordinates.
    """
    time.sleep(5)  # 대기 시간
    try:
        # 비가맹점 선택 좌표 클릭
        context.driver.tap([(500, 660)])
        print("Tapped on coordinates (500, 660) to select a non-member store")

        # 5초 대기
        time.sleep(5)

        # 시작하기 버튼 좌표 클릭
        context.driver.tap([(533, 2090)])
        print("Tapped on coordinates (533, 2090) to click the Start button")
    except Exception as e:
        print(f"Error while selecting a non-member store: {e}")

