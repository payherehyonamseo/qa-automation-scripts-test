import time
from behave import given, when, then
from selenium.common.exceptions import WebDriverException
from driver_manager import DriverManager

@given("launched app payhere4")
def step_lunched_app_payhere4(context):
    """
    Payhere4 앱 실행
    """
    # 5초 대기
    time.sleep(5)
    try:
        # DriverManager를 사용하여 드라이버 초기화
        manager = DriverManager()
        context.driver = manager.initialize_driver()
        print("App launched successfully.")
        time.sleep(5)  # 앱이 안정적으로 실행될 시간을 확보
    except Exception as e:
        print(f"Failed to launch app: {e}")
        raise

@when("perform ID card capture by tapping on coordinates")
def step_id_card_capture(context):
    # 5초 대기
    time.sleep(5)
    try:
        # 좌표 목록 신분증인증 버튼 -> 신분증사본 버튼-> 사진촬용 버튼
        coordinates = [(560, 657), (540, 453), (543, 2029)]

        for coord in coordinates:
            # 좌표 클릭
            context.driver.tap([coord])
            print(f"PASS: Tapped on coordinate {coord}.")
            # 5초 대기
            time.sleep(5)
    except WebDriverException as e:
        print(f"FAIL: Failed during ID card capture process: {e}")

@when("scroll to the bottom using swipe")
def step_scroll_to_bottom_with_swipe(context):
    """
    아래로 끝까지 스와이프
    """
    time.sleep(5)
    try:
        driver = context.driver
        window_size = driver.get_window_size()

        # 스와이프 시작점과 끝점 계산
        start_x = window_size['width'] / 2
        start_y = window_size['height'] * 0.8  # 아래쪽에서 시작
        end_y = window_size['height'] * 0.2  # 위쪽으로 스와이프

        for _ in range(10):  # 최대 10번 스와이프 시도
            driver.swipe(start_x, start_y, start_x, end_y, 500)  # 스와이프 동작
            print("Swiped down.")
            time.sleep(5)  # 스크롤 후 대기
    except Exception as e:
        print(f"FAIL: Unable to swipe to the bottom: {e}")

@when("enter resident registration number and wait")
def step_enter_resident_number(context):
    """
    주민번호 뒷자리 입력
    """
    time.sleep(5)
    try:
        # 좌표 목록: 주민번호 뒷자리 입력 순서
        coordinates = [
            (802, 1717),  # 주민번호 뒷자리 입력 필드 클릭
            (191, 1422),  # 1
            (547, 1620),  # 0
            (188, 1633),  # 6
            (547, 2033),  # 9
            (902, 1415),  # 8
            (543, 1838),  # 2
            (188, 1633),  # 6
            (671, 2029),  # 실명확인 버튼
        ]

        for coord in coordinates:
            # 해당 좌표 클릭
            context.driver.tap([coord])
            print(f"PASS: Tapped on coordinate {coord}.")
            # 5초 대기
            time.sleep(5)
    except WebDriverException as e:
        print(f"FAIL: Unable to complete resident registration number entry: {e}")

@when("enter representative additional information and English name")
def step_enter_representative_info(context):
    """
    대표자 부가 정보 및 영문 성명 입력
    """
    time.sleep(5)
    try:
        # 좌표 목록: 대표자 부가 정보 입력 순서
        coordinates = [
            (973, 855),  # 대표자 부가 정보 입력 필드 클릭
            (557, 533),  # 대표자 영문 성명 입력 필드 클릭
            (647, 1762),  # h
            (590, 1600),  # y
            (909, 1613),  # o
            (755, 1905),  # n
            (124, 1761),  # a
            (855, 1888),  # m
            (231, 1761),  # s
            (282, 1610),  # e
            (909, 1613),  # o
        ]

        for coord in coordinates:
            # 해당 좌표 클릭
            context.driver.tap([coord])
            print(f"PASS: Tapped on coordinate {coord}.")
            # 5초 대기
            time.sleep(5)
    except WebDriverException as e:
        print(f"FAIL: Unable to complete representative information entry: {e}")

@when("enter email address")
def step_enter_email_address(context):
    """
    이메일 주소 입력
    """
    time.sleep(5)
    try:
        # 좌표 목록: 이메일 주소 입력 순서
        coordinates = [
            (503, 775),  # 이메일 입력 필드 클릭
            (647, 1762),  # h
            (590, 1600),  # y
            (909, 1613),  # o
            (755, 1905),  # n
            (124, 1761),  # a
            (855, 1888),  # m
            (231, 1761),  # s
            (282, 1610),  # e
            (909, 1613),  # o
            (315, 2049),  # @
            (1016, 1613), # p
            (124, 1761),  # a
            (590, 1600),  # y
            (647, 1762),  # h
            (282, 1610),  # e
            (386, 1610),  # r
            (282, 1610),  # e
            (724, 2046),  # .
            (805, 1603),  # i
            (755, 1905),  # n
        ]

        for coord in coordinates:
            # 해당 좌표 클릭
            context.driver.tap([coord])
            print(f"PASS: Tapped on coordinate {coord}.")
            # 5초 대기
            time.sleep(5)
    except WebDriverException as e:
        print(f"FAIL: Unable to complete email address entry: {e}")

@when("search and enter postal code and address")
def step_enter_postal_code_and_address(context):
    """
    우편번호 찾기 및 주소 입력
    """
    time.sleep(5)
    try:
        # 좌표 목록: 우편번호 및 주소 입력 순서
        coordinates = [
            (526, 1025),  # 우편번호 찾기
            (530, 299),   # 주소검색 버튼 클릭
            (228, 2043),  # 한/영 전환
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
            (1020, 295),  # 찾기 버튼
            (557, 1080),  # 주소 선택
            (500, 1164),  # 상세주소 입력 필드
            (74, 1472),   # 숫자 입력
            (97, 1134),   # 대표자와 실제 소유자가 동일한 사람입니다
            (547, 2019),  # 다음
        ]

        for coord in coordinates:
            # 해당 좌표 클릭
            context.driver.tap([coord])
            print(f"PASS: Tapped on coordinate {coord}.")
            # 5초 대기
            time.sleep(5)
    except WebDriverException as e:
        print(f"FAIL: Unable to complete postal code and address entry: {e}")