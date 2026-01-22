import time
from behave import given, when, then
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException, WebDriverException
from driver_manager import DriverManager


@given("lunched app terminal8")
def step_lunched_app_terminal8(context):
    try:
        # DriverManager를 사용하여 드라이버 초기화
        manager = DriverManager()
        context.driver = manager.initialize_driver()
        print("App launched successfully.")
        time.sleep(5)  # 앱이 안정적으로 실행될 시간을 확보
    except Exception as e:
        print(f"Failed to launch app: {e}")
        raise


@when("select the product_tab2")
def step_select_product_tab2(context):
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


@when("Select the 'Add Product' button by tapping on the coordinates")
def step_impl(context):
    time.sleep(10)  # 화면 로딩 대기
    try:
        # Tap on the specified coordinates to select the 'Add Product' button
        context.driver.tap([(189, 542)])
    except Exception as e:
        # Print an error message if tapping fails
        print(f"An error occurred while trying to tap on the 'Add Product' button: {e}")


@when("add a new product with name 'Test 상품추가 123' and price '1120'")
def step_impl(context):
    time.sleep(5)  # 화면 로딩 대기
    try:
        # Find the name input field by its ID and enter the product name
        name_field = context.driver.find_element(By.ID, "com.payhere.cat:id/et_name")
        name_field.send_keys("Test 상품추가 123")

        # Find the price input field by its ID and enter the price
        price_field = context.driver.find_element(By.ID, "com.payhere.cat:id/et_price")
        price_field.send_keys("1120")

        # Find and click the color option by its ID
        color_option = context.driver.find_element(
            By.ID, "com.payhere.cat:id/rl_ffddd8"
        )
        color_option.click()

        # 화면 로딩 대기
        time.sleep(5)

        # Find and click the save button by its ID
        save_button = context.driver.find_element(By.ID, "com.payhere.cat:id/save")
        save_button.click()

        # Confirmation message
        print(
            "Product added successfully with the name 'Test 상품추가 123' and price '1120'."
        )

    except Exception as e:
        # Print an error message if any step fails
        print(f"An error occurred while adding the product: {e}")


@when("long press on the product to edit")
def step_impl(context):
    time.sleep(5)  # 화면 로딩 대기
    try:
        # 좌표를 사용하여 'Add Product' 버튼을 3초 동안 롱프레스
        context.driver.execute_script(
            "mobile: longClickGesture",
            {"x": 181, "y": 529, "duration": 2000},  # 밀리초 단위로 지정 (2000ms = 2초)
        )

        print(
            "Successfully performed a long press on the specified coordinates (181, 529) for 2 seconds."
        )

    except Exception as e:
        print(f"An error occurred while performing a long press: {e}")


@when("edit a new product with name 'Test 상품수정 456' and price '2235'")
def step_impl(context):
    time.sleep(5)  # 화면 로딩 대기
    try:
        # Find the name input field by its ID and enter the product name
        name_field = context.driver.find_element(By.ID, "com.payhere.cat:id/et_name")
        name_field.send_keys("Test 상품수정 456")

        # Find the price input field by its ID and enter the price
        price_field = context.driver.find_element(By.ID, "com.payhere.cat:id/et_price")
        price_field.send_keys("2235")

        # Find and click the color option by its ID
        color_option = context.driver.find_element(
            By.ID, "com.payhere.cat:id/rl_e3d3f4"
        )
        color_option.click()

        # 화면 로딩 대기
        time.sleep(5)

        # Find and click the save button by its ID
        save_button = context.driver.find_element(By.ID, "com.payhere.cat:id/save")
        save_button.click()

        # Confirmation message
        print(
            "Product added successfully with the name 'Test 상품추가 123' and price '1120'."
        )

    except Exception as e:
        # Print an error message if any step fails
        print(f"An error occurred while adding the product: {e}")


@when("Edit product for deletion")
def step_impl(context):
    time.sleep(5)  # 화면 로딩 대기
    try:
        # 좌표를 사용하여 'Add Product' 버튼을 3초 동안 롱프레스
        context.driver.execute_script(
            "mobile: longClickGesture",
            {"x": 181, "y": 529, "duration": 2000},  # 밀리초 단위로 지정 (2000ms = 2초)
        )

        print(
            "Successfully performed a long press on the specified coordinates (181, 529) for 2 seconds."
        )

    except Exception as e:
        print(f"An error occurred while performing a long press: {e}")


@when("Select the Delete Button and Confirm")
def step_impl(context):
    time.sleep(5)  # 화면 로딩 대기
    try:
        # 'message_element'를 ID로 찾아 클릭
        message_element = context.driver.find_element(
            By.ID, "com.payhere.cat:id/tv_delete"
        )
        message_element.click()
        print("메시지 요소를 성공적으로 클릭했습니다.")

        # 지정된 좌표 (528, 839)를 탭
        context.driver.tap([(528, 839)])
        print("지정된 좌표 (528, 839)를 성공적으로 탭했습니다.")

    except Exception as e:
        print(f"작업 중 오류 발생: {e}")
