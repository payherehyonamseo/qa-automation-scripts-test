import time
import cv2
import numpy as np
from PIL import Image
from io import BytesIO
from behave import given, when, then
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from driver_manager import DriverManager


def capture_screen(driver, save_path=None):
    """현재 화면을 캡처하고 Pillow Image 객체로 반환하며, 파일 경로가 주어지면 이미지를 저장합니다."""
    screenshot = driver.get_screenshot_as_png()
    image = Image.open(BytesIO(screenshot))
    if save_path:
        image.save(save_path)
    return image


def compare_images(image1, image2, threshold=0.1):
    """두 이미지를 비교하고 차이 비율을 반환합니다. 차이가 threshold보다 크면 True 반환."""
    img1 = np.array(image1.convert("RGB"))
    img2 = np.array(image2.convert("RGB"))
    img1 = cv2.cvtColor(img1, cv2.COLOR_RGB2GRAY)
    img2 = cv2.cvtColor(img2, cv2.COLOR_RGB2GRAY)

    if img1.shape != img2.shape:
        return 1.0  # 이미지 크기가 다르면 완전히 다른 이미지로 간주

    diff = cv2.absdiff(img1, img2)
    _, thresh = cv2.threshold(diff, 30, 255, cv2.THRESH_BINARY)
    diff_ratio = np.sum(thresh) / (255 * img1.size)

    return diff_ratio  # 차이 비율 반환


@given("lunched app terminal9")
def step_lunched_app_terminal9(context):
    try:
        # DriverManager를 사용하여 드라이버 초기화
        manager = DriverManager()
        context.driver = manager.initialize_driver()
        print("App launched successfully.")
        time.sleep(5)  # 앱이 안정적으로 실행될 시간을 확보
    except Exception as e:
        print(f"Failed to launch app: {e}")
        raise


@when("select the product_tab3")
def step_select_product_tab3(context):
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


@when("navigate to grid view and capture screen")
def step_capture_grid_view(context):
    try:
        grid_element = WebDriverWait(context.driver, 10).until(
            EC.presence_of_element_located((By.ID, "com.payhere.cat:id/iv_rv_grid"))
        )
        context.reference_image = capture_screen(
            context.driver, "/Users/danielseo/Desktop/image/grid_view.png"
        )
        print("PASS: Grid view 화면을 캡처했습니다.")
    except TimeoutException:
        print("FAIL: Grid view 요소가 화면에 나타나지 않았습니다.")


@when("navigate to list view, capture screen and compare")
def step_capture_list_view_and_compare(context):
    try:
        list_element = WebDriverWait(context.driver, 10).until(
            EC.presence_of_element_located((By.ID, "com.payhere.cat:id/iv_rv_list"))
        )
        list_element.click()
        print("PASS: List view로 전환 후 화면을 캡처합니다.")
        time.sleep(3)
        context.new_image = capture_screen(
            context.driver, "/Users/danielseo/Desktop/image/list_view.png"
        )
    except TimeoutException:
        print("FAIL: List view 요소가 화면에 나타나지 않았습니다.")


@then("screen comparison should pass if views are different")
def step_compare_images(context):
    try:
        diff_ratio = compare_images(context.reference_image, context.new_image)

        if diff_ratio == 0:
            print(f"FAIL: Grid view와 List view 화면이 100% 동일합니다.")
        elif diff_ratio > 0:
            print(
                f"PASS: Grid view와 List view 화면이 다릅니다. 차이 비율: {diff_ratio * 100:.2f}%"
            )
        else:
            print("FAIL: 화면 비교 결과를 평가하는 데 문제가 발생했습니다.")
    except Exception as error:
        print("예상치 못한 오류가 발생했습니다:", error)
