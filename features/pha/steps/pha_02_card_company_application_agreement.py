import time
from behave import given, when, then
from selenium.common.exceptions import WebDriverException
from driver_manager import DriverManager


@given("launched app payhere2")
def step_lunched_app_payhere2(context):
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


@when("agree to use non-face-to-face service")
def step_agree_to_non_face_to_face_service(context):
    """
    Agree to the non-face-to-face service by tapping specified coordinates.
    """
    try:
        # Tap on the first coordinate
        context.driver.tap([(278, 466)])
        print("Tapped on coordinates (278, 466) to start agreement process")
        time.sleep(5)  # Wait for 5 seconds

        # Tap on the second coordinate
        context.driver.tap([(114, 708)])
        print("Tapped on coordinates (114, 708) to complete agreement process")
    except WebDriverException as e:
        print(f"Error while agreeing to non-face-to-face service: {e}")
        raise


@then("scroll to the bottom of the screen")
def step_scroll_to_bottom(context):
    """
    Scroll to the bottom of the screen until no more content is available.
    """
    try:
        last_position = None
        while True:
            # 현재 화면의 끝 위치를 계산
            current_position = context.driver.page_source

            # 더 이상 스크롤할 수 없으면 종료
            if current_position == last_position:
                print("Reached the bottom of the screen.")
                break

            # 스크롤 동작
            context.driver.swipe(
                start_x=500, start_y=1800, end_x=500, end_y=300, duration=800
            )
            print("Scrolled down.")
            time.sleep(5)  # 안정화를 위해 대기

            # 현재 위치를 기록
            last_position = current_position
    except WebDriverException as e:
        print(f"Error while scrolling: {e}")
        raise


@when("agree to the non-face-to-face terms of service")
def step_agree_to_terms(context):
    """
    Tap on coordinates to agree to the non-face-to-face terms of service.
    """
    time.sleep(5)  # 대기 시간 5초
    try:
        # 첫 번째 좌표 클릭 / 예, 동의합니다.
        context.driver.tap([(114, 1654)])
        print("Tapped on coordinates (114, 1560) for initial agreement")
        time.sleep(5)  # 대기 시간 5초

        # 두 번째 좌표 클릭 / 내용을 확인했으며 이에 동의합니다.
        context.driver.tap([(567, 2036)])
        print("Tapped on coordinates (567, 2036) for final agreement (1st tap)")
        time.sleep(5)  # 대기 시간 5초

        # 세 번째 좌표 클릭 / 다음
        context.driver.tap([(567, 2036)])
        print("Tapped on coordinates (567, 2036) for final agreement (2nd tap)")
        time.sleep(5)  # 대기 시간 5초

    except WebDriverException as e:
        print(f"Error while agreeing to terms: {e}")
        raise


@when("enter representative's name")
def step_enter_representative_name(context):
    """
    Enter the representative's name by tapping specified coordinates.
    """
    try:
        # 대표자 성명
        context.driver.tap([(500, 560)])
        print("Tapped on coordinates (500, 557)")
        time.sleep(5)  # Wait for 5 seconds

        # 이름 입
        name_coordinates = [
            (486, 1617),  # ㅅ
            (755, 1758),  # ㅓ
            (540, 1764),  # ㅎ
            (597, 1613),  # ㅛ
            (230, 1758),  # ㄴ
            (850, 1758),  # ㅏ
            (124, 1758),  # ㅁ
        ]

        for coord in name_coordinates:
            context.driver.tap([coord])
            print(f"Tapped on coordinates {coord}")
            time.sleep(5)  # Wait for 5 seconds after each tap
    except WebDriverException as e:
        print(f"Error while entering representative's name: {e}")


@when("tap_input_birth_date")
def step_tap_input_birth_date(context):
    """
    Perform a series of taps on specified coordinates with delays in between.
    """
    try:
        # 첫 번째 좌표 클릭
        context.driver.tap([(325, 775)])
        print("Tapped on coordinates (325, 775)")
        time.sleep(5)  # 5초 대기

        # 숫자 좌표 순차 클릭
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
            print(f"Tapped on coordinates {coord}")
            time.sleep(5)  # 각 클릭 후 5초 대기

        # 5초 대기
        print("Waiting for 5 seconds before next steps...")
        time.sleep(5)

        # 두 번째 좌표 클릭
        context.driver.tap([(724, 775)])
        print("Tapped on coordinates (724, 775)")
        time.sleep(5)  # 5초 대기

        # 마지막 좌표 클릭
        context.driver.tap([(74, 1472)])
        print("Tapped on coordinates (74, 1472)")
        time.sleep(5)  # 5초 대기

    except WebDriverException as e:
        print(f"Error during coordinated clicks: {e}")


@when("input and verify phone number")
def step_input_and_verify_phone_number(context):
    """
    Perform taps to input and verify a phone number by following the specified coordinates.
    """
    try:
        # 첫 번째 좌표 클릭
        context.driver.tap([(57, 993)])
        print("Tapped on coordinates (57, 993)")
        time.sleep(5)  # 5초 대기

        # 두 번째 좌표 클릭
        context.driver.tap([(520, 1174)])
        print("Tapped on coordinates (520, 1174)")
        time.sleep(5)  # 5초 대기

        # 숫자 좌표 순차 클릭
        coordinates = [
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

        for coord in coordinates:
            context.driver.tap([coord])
            print(f"Tapped on coordinates {coord}")
            time.sleep(5)  # 각 클릭 후 5초 대기

        # 5초 대기
        print("Waiting for 5 seconds after completing all taps.")
        time.sleep(5)

        # 마지막 좌표 클릭
        context.driver.tap([(547, 1285)])
        print("Tapped on coordinates (547, 1285)")
        time.sleep(5)  # 5초 대기

    except WebDriverException as e:
        print(f"Error during phone number input and verification: {e}")


@when("enter business name and registration number")
def step_enter_business_info(context):
    """
    Enter the business name and registration number by tapping specified coordinates.
    """
    try:
        # 상호명 입력 시작
        context.driver.tap([(527, 631)])
        print("Tapped on coordinates (527, 631) to start entering business name")
        time.sleep(5)

        # 상호명 입력
        name_coordinates = [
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

        for coord in name_coordinates:
            context.driver.tap([coord])
            print(f"Tapped on coordinates {coord}")
            time.sleep(5)  # Wait for 5 seconds after each tap

        print("Business name entered successfully. Waiting 5 seconds.")
        time.sleep(5)

        # 사업자등록번호 입력 시작
        context.driver.tap([(520, 882)])
        print(
            "Tapped on coordinates (520, 882) to start entering business registration number"
        )
        time.sleep(5)

        # 사업자등록번호 입력
        number_coordinates = [
            (413, 2033),  # 0
            (154, 1506),  # 1
            (409, 1509),  # 2
            (671, 1503),  # 3
            (150, 1690),  # 4
            (406, 1687),  # 5
            (678, 1680),  # 6
            (154, 1855),  # 7
            (413, 1855),  # 8
            (667, 1855),  # 9
        ]

        for coord in number_coordinates:
            context.driver.tap([coord])
            print(f"Tapped on coordinates {coord}")
            time.sleep(5)  # Wait for 5 seconds after each tap

        print("Business registration number entered successfully. Waiting 5 seconds.")
        time.sleep(5)

        # 다음 버튼 클릭
        context.driver.tap([(540, 1167)])
        print("Tapped on coordinates (540, 1167) for Next button")
        time.sleep(5)

    except WebDriverException as e:
        print(f"Error while entering business information: {e}")
        raise


@when("input business place information")
def step_input_business_place_information(context):
    """
    Input business place information by performing specified taps with delays.
    """
    try:
        # 간판명 입력 시작
        context.driver.tap([(100, 627)])
        print("Tapped on coordinates (100, 627) for business name")
        time.sleep(5)

        # 사업장 주소 입력 시작
        context.driver.tap([(517, 909)])
        print("Tapped on coordinates (517, 909) for business address")
        time.sleep(5)

        # 주소 검색 버튼 클릭
        context.driver.tap([(460, 315)])
        print("Tapped on coordinates (460, 171) for address search button")
        time.sleep(5)

        # 주소 입력
        address_coordinates = [
            (386, 1610),  # ㄱ
            (861, 1761),  # ㅏ
            (335, 1754),  # ㅇ
            (225, 1758),  # ㄴ
            (861, 1761),  # ㅏ
            (127, 1754),  # ㅁ
            (282, 1607),  # ㄷ
            (906, 1600),  # ㅐ
            (439, 1758),  # ㄹ
            (644, 1764),  # ㅗ
        ]

        for coord in address_coordinates:
            context.driver.tap([coord])
            print(f"Tapped on coordinates {coord}")
            time.sleep(5)  # 각 클릭 후 5초 대기

        print("Address entered successfully. Waiting 5 seconds.")
        time.sleep(5)

        # 찾기 버튼 클릭
        context.driver.tap([(1020, 295)])
        print("Tapped on coordinates (1020, 295) for search button")
        time.sleep(5)

        # 주소 선택
        context.driver.tap([(557, 1080)])
        print("Tapped on coordinates (557, 1080) to select address")
        time.sleep(5)

        # 상세 주소 입력
        context.driver.tap([(533, 1043)])
        print("Tapped on coordinates (533, 1043) for detailed address")
        time.sleep(5)

        # 숫자 입력
        context.driver.tap([(74, 1472)])  # 1
        print("Tapped on coordinates (74, 1472) for number input")
        time.sleep(5)

        # 매장 면적 입력
        context.driver.tap([(523, 1033)])
        print("Tapped on coordinates (483, 1062) for store size")
        time.sleep(5)

        # 면적 숫자 입력
        area_coordinates = [(154, 1684), (416, 1687)]  # 4  # 5

        for coord in area_coordinates:
            context.driver.tap([coord])
            print(f"Tapped on coordinates {coord}")
            time.sleep(5)  # 각 클릭 후 5초 대기

        # 다음 버튼 클릭
        context.driver.tap([(546, 1167)])
        print("Tapped on coordinates (546, 1167) for next button")
        time.sleep(5)

    except WebDriverException as e:
        print(f"Error while inputting business place information: {e}")
        raise


@when("finalize information input")
def step_finalize_information_input(context):
    """
    Perform the final steps to input and confirm all required information.
    """
    try:
        # 신규 가맹점 가입
        context.driver.tap([(543, 560)])
        print("Tapped on coordinates (543, 560) for new affiliate registration")
        time.sleep(5)  # 5초 대기

        # 개인 사업자 선택
        context.driver.tap([(543, 560)])
        print("Tapped on coordinates (543, 560) for individual business owner")
        time.sleep(5)  # 5초 대기

        # 단독 대표자 선택
        context.driver.tap([(543, 560)])
        print("Tapped on coordinates (543, 560) for sole proprietor")
        time.sleep(5)  # 5초 대기

        # 인허가 대상 업종이 아니에요 선택
        context.driver.tap([(523, 882)])
        print("Tapped on coordinates (523, 882) for non-license-required industry")
        time.sleep(5)  # 5초 대기

        # 기타 선택
        context.driver.tap([(547, 1057)])
        print("Tapped on coordinates (547, 1057) for 'etc'")
        time.sleep(5)  # 5초 대기

        # 맞아요 선택
        context.driver.tap([(537, 2022)])
        print("Tapped on coordinates (537, 2022) for 'yes, that's correct'")
        time.sleep(5)  # 5초 대기

    except WebDriverException as e:
        print(f"Error during final information input process: {e}")
        raise
