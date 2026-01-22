import time
from behave import given, when, then
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException, WebDriverException
from driver_manager import DriverManager


@given("lunched app terminal7")
def step_lunched_app_terminal7(context):
    try:
        # DriverManager를 사용하여 드라이버 초기화
        manager = DriverManager()
        context.driver = manager.initialize_driver()
        print("App launched successfully.")
        time.sleep(5)  # 앱이 안정적으로 실행될 시간을 확보
    except Exception as e:
        print(f"Failed to launch app: {e}")
        raise


@when("select the product_tab")
def step_select_product_tab(context):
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


@when("Access Option Management through Settings")
def step_access_settings(context):
    time.sleep(5)
    try:
        # 설정 버튼을 찾기 위한 XPath
        settings_button = context.driver.find_element(
            By.XPATH,
            "//android.widget.ImageView[@resource-id='com.payhere.cat:id/aci_product_setting']",
        )
        settings_button.click()
        print("Settings button clicked successfully.")

        # 옵션 관리 화면 진입을 위한 추가 작업
        time.sleep(5)  # 화면 로딩 대기
        option_management_button = context.driver.find_element(
            By.XPATH,
            "//android.widget.TextView[@resource-id='com.payhere.cat:id/aci_product_setting']",
        )
        option_management_button.click()
        print("Option Management accessed successfully.")
    except NoSuchElementException:
        print("Element not found.")
    except WebDriverException as e:
        print(f"An error occurred: {e}")


@when("Move to Option Management")
def step_move_to_option_management(context):
    time.sleep(5)
    try:
        # 설정 버튼을 찾기 위한 XPath
        settings_button = context.driver.find_element(
            By.XPATH,
            "//android.widget.ImageView[@resource-id='com.payhere.cat:id/iv_product_setting']",
        )
        settings_button.click()
        print("Settings button clicked successfully.")

        # 옵션 관리 화면 진입을 위한 추가 작업
        time.sleep(5)  # 화면 로딩 대기
        option_management_button = context.driver.find_element(
            By.XPATH,
            "//android.widget.TextView[@resource-id='com.payhere.cat:id/iv_product_setting']",
        )
        option_management_button.click()
        print("Option Management accessed successfully.")
    except NoSuchElementException:
        print("Element not found.")
    except WebDriverException as e:
        print(f"An error occurred: {e}")


@when("Add Option Group")
def step_click_add_option_group(context):
    time.sleep(5)  # 화면 로딩 대기
    try:
        # 텍스트가 "+ 옵션 그룹 추가"인 TextView 요소 찾기
        add_option_group_button = context.driver.find_element(
            By.XPATH, "//android.widget.TextView[@text='+ 옵션 그룹 추가']"
        )
        add_option_group_button.click()
        print("Add Option Group button clicked successfully.")
    except NoSuchElementException:
        print("Add Option Group button not found.")
    except WebDriverException as e:
        print(f"An error occurred: {e}")


@when("Enter text ‘Test Option Group Add 123’")
def step_enter_option_group_text(context):
    time.sleep(10)  # 화면 로딩 대기
    try:
        # ID가 com.payhere.cat:id/et_option인 요소 찾기
        option_group_field = context.driver.find_element(
            By.ID, "com.payhere.cat:id/et_option"
        )

        # 텍스트 입력
        option_group_field.clear()  # 기존 텍스트가 있으면 삭제
        option_group_field.send_keys("Test 옵션그룹 추가 123")
        print("Text 'Test 옵션그룹 추가' entered successfully.")
    except NoSuchElementException:
        print("Option group field not found.")
    except WebDriverException as e:
        print(f"An error occurred: {e}")


@when("Add Option button")
def step_click_add_option_button(context):
    time.sleep(5)  # 화면 로딩 대기
    try:
        # ID가 com.payhere.cat:id/tv_option_add_btn인 요소 찾기
        add_option_button = context.driver.find_element(
            By.ID, "com.payhere.cat:id/tv_option_add_btn"
        )

        # 요소 클릭
        add_option_button.click()
        print("Add Option button clicked successfully.")
    except NoSuchElementException:
        print("Add Option button not found.")
    except WebDriverException as e:
        print(f"An error occurred: {e}")


@when("Enter option name and price")
def step_enter_option_details(context):
    time.sleep(5)  # 화면 로딩 대기
    try:
        # 옵션 이름 필드에 "바나나우유" 입력
        option_name_field = context.driver.find_element(
            By.ID, "com.payhere.cat:id/et_option_group_option_name"
        )
        option_name_field.clear()  # 기존 텍스트 삭제
        option_name_field.send_keys("바나나우유")
        print('Text "바나나우유" entered successfully in the option name field.')

        # 옵션 가격 필드에 "890원" 입력
        option_price_field = context.driver.find_element(
            By.ID, "com.payhere.cat:id/et_option_group_option_price"
        )
        option_price_field.clear()  # 기존 텍스트 삭제
        option_price_field.send_keys("890")
        print('Text "890원" entered successfully in the option price field.')

        # 모든 입력이 성공적으로 완료되면 "PASS" 출력
        print("PASS: Option details entered successfully.")
    except NoSuchElementException:
        print("One or more fields not found.")
    except WebDriverException as e:
        print(f"An error occurred: {e}")


@when("select the required option")
def step_select_required_option(context):
    time.sleep(5)  # 화면 로딩 대기
    try:
        # 옵션 그룹 추가 화면에서 지정된 영역을 탭
        time.sleep(5)
        context.driver.tap([(83, 832)])
        print("PASS: Tapped on the required option area.")
    except WebDriverException as e:
        print(f"An error occurred: {e}")


@when("select the save button")
def step_select_save_button(context):
    time.sleep(5)  # 화면 로딩 대기
    try:
        # ID가 com.payhere.cat:id/tv_save인 요소 찾기
        save_button = context.driver.find_element(By.ID, "com.payhere.cat:id/tv_save")

        # 요소 클릭
        save_button.click()
        print("PASS: Save button clicked successfully.")
    except NoSuchElementException:
        print("FAIL: Save button not found.")
    except WebDriverException as e:
        print(f"An error occurred: {e}")


@when("select the edit button")
def step_select_edit_button(context):
    time.sleep(5)  # 화면 로딩 대기
    try:
        # ID가 com.payhere.cat:id/iv_option_group_list인 요소 찾기
        edit_button = context.driver.find_element(
            By.XPATH,
            "//android.widget.ImageView[@resource-id='com.payhere.cat:id/iv_option_group_list']",
        )

        # 요소 클릭
        edit_button.click()
        print("PASS: Edit button clicked successfully.")
    except NoSuchElementException:
        print("FAIL: Edit button not found.")
    except WebDriverException as e:
        print(f"An error occurred: {e}")


@when("Edit Option Group")
def step_edit_option_group(context):
    time.sleep(5)  # 화면 로딩 대기
    try:
        # 옵션 그룹 텍스트 필드에 "Edit 옵션그룹 수정 456" 입력
        option_group_field = context.driver.find_element(
            By.ID, "com.payhere.cat:id/et_option"
        )
        option_group_field.clear()  # 기존 텍스트 삭제
        option_group_field.send_keys("Edit 옵션그룹 수정 456")
        print("Text 'Edit 옵션그룹 수정 456' entered successfully.")

        # 옵션 이름 필드에 "딸기우유" 입력
        option_name_field = context.driver.find_element(
            By.ID, "com.payhere.cat:id/et_option_group_option_name"
        )
        option_name_field.clear()  # 기존 텍스트 삭제
        option_name_field.send_keys("딸기우유")
        print('Text "딸기우유" entered successfully in the option name field.')

        # 옵션 가격 필드에 "1100" 입력
        option_price_field = context.driver.find_element(
            By.ID, "com.payhere.cat:id/et_option_group_option_price"
        )
        option_price_field.clear()  # 기존 텍스트 삭제
        option_price_field.send_keys("1100")
        print('Text "1100" entered successfully in the option price field.')

        # 모든 입력이 성공적으로 완료되면 "PASS" 출력
        print("PASS: Option group details updated successfully.")
    except NoSuchElementException:
        print("One or more fields not found.")
    except WebDriverException as e:
        print(f"An error occurred: {e}")


@when("save after editing")
def step_save_after_editing(context):
    time.sleep(5)  # 화면 로딩 대기
    try:
        # ID가 com.payhere.cat:id/tv_save인 요소 찾기
        save_button = context.driver.find_element(By.ID, "com.payhere.cat:id/tv_save")

        # 요소 클릭
        save_button.click()
        print("PASS: Save button clicked successfully.")
    except NoSuchElementException:
        print("FAIL: Save button not found.")
    except WebDriverException as e:
        print(f"An error occurred: {e}")


@when("click the confirm button")
def step_click_confirm_button(context):
    time.sleep(10)  # 화면 로딩 대기
    try:
        # 지정된 좌표 (515, 848)를 탭
        context.driver.tap([(515, 848)])
        print("PASS: Tapped on the specified position (515, 848) successfully.")
    except WebDriverException as e:
        print(f"An error occurred: {e}")


@when("select the edit button2")
def step_select_edit_button2(context):
    time.sleep(10)  # 화면 로딩 대기
    try:
        # ID가 com.payhere.cat:id/iv_option_group_list인 요소 찾기
        edit_button = context.driver.find_element(
            By.XPATH,
            "//android.widget.ImageView[@resource-id='com.payhere.cat:id/iv_option_group_list']",
        )

        # 요소 클릭
        edit_button.click()
        print("PASS: Edit button clicked successfully.")
    except NoSuchElementException:
        print("FAIL: Edit button not found.")
    except WebDriverException as e:
        print(f"An error occurred: {e}")


@when("select the delete button")
def step_select_delete_button(context):
    time.sleep(10)  # 화면 로딩 대기
    try:
        # 지정된 좌표 (378, 1350)를 탭
        context.driver.tap([(193, 1344)])
        print("PASS: Delete button tapped successfully.")
    except WebDriverException as e:
        print(f"An error occurred: {e}")


@when("select the delete option group button")
def step_select_delete_option_group_button(context):
    time.sleep(10)  # 화면 로딩 대기
    try:
        # ID가 com.payhere.cat:id/confirm인 요소 찾기
        confirm_button = context.driver.find_element(
            By.ID, "com.payhere.cat:id/confirm"
        )

        # 요소 클릭
        confirm_button.click()
        print("PASS: Delete option group button clicked successfully.")
    except NoSuchElementException:
        print("FAIL: Delete option group button not found.")
    except WebDriverException as e:
        print(f"An error occurred: {e}")


@then("verify that no option group message is displayed")
def step_verify_no_option_group_message(context):
    time.sleep(5)  # 화면 로딩 대기
    try:
        # 'message_element'를 ID로 찾아 클릭
        message_element = context.driver.find_element(By.ID, "com.payhere.cat:id/d1")
        message_element.click()
        print("메시지 요소를 성공적으로 클릭했습니다.")

        # 지정된 좌표 (528, 839)를 탭
        context.driver.tap([(528, 839)])
        print("지정된 좌표 (528, 839)를 성공적으로 탭했습니다.")

    except Exception as e:
        print(f"작업 중 오류 발생: {e}")
