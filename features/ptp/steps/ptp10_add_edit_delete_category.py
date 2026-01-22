import time
from behave import given, when, then
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException, WebDriverException
from driver_manager import DriverManager


@given("lunched app terminal10")
def step_lunched_app_terminal10(context):
    try:
        # DriverManager를 사용하여 드라이버 초기화
        manager = DriverManager()
        context.driver = manager.initialize_driver()
        print("App launched successfully.")
        time.sleep(5)  # 앱이 안정적으로 실행될 시간을 확보
    except Exception as e:
        print(f"Failed to launch app: {e}")
        raise


@when("select the product_tab4")
def step_select_product_tab4(context):
    time.sleep(5)
    try:
        product_image = context.driver.find_element(
            By.XPATH,
            '//android.widget.LinearLayout[@content-desc="상품"]/android.widget.ImageView',
        )
        product_image.click()
        print("PASS: Product image clicked successfully.")
    except NoSuchElementException:
        print("FAIL: Product image not found.")
    except WebDriverException as e:
        print(f"An error occurred: {e}")


@when("Select the Add Category button")
def step_select_add_category(context):
    time.sleep(5)
    try:
        # ID로 요소 찾기 및 클릭
        element = context.driver.find_element(By.ID, "com.payhere.cat:id/name")
        element.click()
        print("PASS: RecyclerView의 항목을 클릭했습니다.")
    except NoSuchElementException:
        print("FAIL: 지정된 요소를 찾을 수 없습니다.")
    except Exception as e:
        print(f"예상치 못한 오류 발생: {e}")


@when("input text '테스트ENG123' into et_name field")
def step_input_text_into_et_name(context):
    time.sleep(10)
    try:
        # com.payhere.cat:id/et_name 요소 찾기
        name_field = context.driver.find_element(By.ID, "com.payhere.cat:id/et_name")

        # 텍스트 필드에 '테스트ENG123' 입력
        name_field.clear()  # 기존 텍스트가 있으면 삭제
        name_field.send_keys("테스트ENG123")
        print("PASS: '테스트ENG123' 텍스트가 et_name 필드에 입력되었습니다.")
    except NoSuchElementException:
        print("FAIL: et_name 필드를 찾을 수 없습니다.")


@when("click on the save button")
def step_click_save_button(context):
    time.sleep(10)
    try:
        # 특정 좌표 (624, 106)에서 탭으로 클릭 수행
        context.driver.tap([(624, 106)])
        print("PASS: Save 버튼을 지정된 좌표에서 클릭했습니다.")
    except WebDriverException as e:
        print("FAIL: Save 버튼을 탭으로 클릭할 수 없습니다.")
    except Exception as e:
        print(f"예상치 못한 오류 발생: {e}")


@when("long press on the specified coordinates for 2 seconds")
def step_long_press_on_coordinates(context):
    time.sleep(10)  # 화면 로딩 대기
    try:
        # execute_script를 사용하여 (110, 225) 좌표에서 2초 동안 롱 프레스 수행
        context.driver.execute_script(
            "mobile: longClickGesture",
            {"x": 110, "y": 225, "duration": 2000},  # 밀리초 단위로 지정 (2000ms = 2초)
        )

        print(
            "Successfully performed a long press on the specified coordinates (110, 240) for 2 seconds."
        )

    except Exception as e:
        print(f"An error occurred while performing a long press: {e}")


@when("input text 'edit테스트987' into et_name field")
def step_input_text_edit(context):
    time.sleep(10)
    try:
        # com.payhere.cat:id/et_name 요소 찾기
        name_field = context.driver.find_element(By.ID, "com.payhere.cat:id/et_name")

        # 텍스트 필드에 'edit테스트987' 입력
        name_field.clear()  # 기존 텍스트가 있으면 삭제
        name_field.send_keys("edit테스트987")
        print("PASS: 'edit테스트987' 텍스트가 et_name 필드에 입력되었습니다.")
    except NoSuchElementException:
        print("FAIL: et_name 필드를 찾을 수 없습니다.")


@when("click on the save button2")
def step_click_save_button2(context):
    time.sleep(10)
    try:
        # 특정 좌표 (624, 106)에서 탭으로 클릭 수행
        context.driver.tap([(624, 106)])
        print("PASS: Save 버튼을 지정된 좌표에서 클릭했습니다.")
    except WebDriverException as e:
        print("FAIL: Save 버튼을 탭으로 클릭할 수 없습니다.")
    except Exception as e:
        print(f"예상치 못한 오류 발생: {e}")


@when("long press on the specified coordinates for 2 seconds2")
def step_long_press_on_coordinates2(context):
    time.sleep(10)  # 화면 로딩 대기
    try:
        # execute_script를 사용하여 (110, 225) 좌표에서 2초 동안 롱 프레스 수행
        context.driver.execute_script(
            "mobile: longClickGesture",
            {"x": 110, "y": 225, "duration": 2000},  # 밀리초 단위로 지정 (2000ms = 2초)
        )

        print(
            "Successfully performed a long press on the specified coordinates (110, 240) for 2 seconds."
        )

    except Exception as e:
        print(f"An error occurred while performing a long press: {e}")


@when("click on the delete button")
def step_click_delete_button(context):
    time.sleep(5)  # 화면 로딩 대기
    try:
        # com.payhere.cat:id/tv_delete 요소 찾기 및 클릭
        delete_button = context.driver.find_element(
            By.ID, "com.payhere.cat:id/tv_delete"
        )
        delete_button.click()
        print("PASS: Delete 버튼을 클릭했습니다.")
    except NoSuchElementException:
        print("FAIL: Delete 버튼을 찾을 수 없습니다.")
    except Exception as e:
        print(f"예상치 못한 오류 발생: {e}")


@when("click on the confirm button")
def step_click_confirm_button(context):
    time.sleep(5)  # 화면 로딩 대기
    try:
        # com.payhere.cat:id/ll_confirm 요소 찾기 및 클릭
        confirm_button = context.driver.find_element(
            By.ID, "com.payhere.cat:id/ll_confirm"
        )
        confirm_button.click()
        print("PASS: Confirm 버튼을 클릭했습니다.")
    except NoSuchElementException:
        print("FAIL: Confirm 버튼을 찾을 수 없습니다.")
    except Exception as e:
        print(f"예상치 못한 오류 발생: {e}")


@when("long press on product for 2 seconds")
def step_long_press_on_product(context):
    time.sleep(10)  # Allow time for the screen to load
    try:
        # Perform a long press for 2 seconds at coordinates (174, 522) using execute_script
        context.driver.execute_script(
            "mobile: longClickGesture",
            {
                "x": 174,
                "y": 522,
                "duration": 2000,
            },  # Duration in milliseconds (2000ms = 2 seconds)
        )

        print(
            "Successfully performed a long press on the specified coordinates (174, 522) for 2 seconds."
        )

    except Exception as e:
        print(f"An error occurred while performing a long press: {e}")
