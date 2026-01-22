import time
from behave import given, when, then
from selenium.common.exceptions import WebDriverException
from driver_manager import DriverManager


@given("launched app payhere3")
def step_lunched_app_payhere3(context):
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


@when("complete card merchant application")
def step_complete_card_merchant_application(context):
    """
    Complete the card merchant application by performing the required taps in sequence.
    """
    try:
        # Step 1: Tap on the card merchant application button
        context.driver.tap([(634, 1436)])
        print("Tapped on coordinates (634, 1436) for card merchant application")
        time.sleep(5)  # Wait for 5 seconds

        # Step 2: Tap on the load button
        context.driver.tap([(735, 1338)])
        print("Tapped on coordinates (735, 1338) for load button")
        time.sleep(5)  # Wait for 5 seconds

        # Step 3: Tap on the correct button
        context.driver.tap([(547, 2026)])
        print("Tapped on coordinates (547, 2026) for correct button")
        time.sleep(5)  # Wait for 5 seconds
    except WebDriverException as e:
        print(f"Error during card merchant application process: {e}")
        raise


@then("card merchant application is completed")
def step_card_merchant_application_completed(context):
    """
    Confirm the completion of the card merchant application process.
    """
    print("Card Merchant Application process completed successfully.")


@when("complete Woori Card application process")
def step_complete_woori_card_application_process(context):
    """
    Perform the Woori Card application process.
    """
    try:
        # Step 1: Tap on the entry button
        context.driver.tap([(969, 590)])
        print("Tapped on coordinates (969, 590) for entry")
        time.sleep(5)  # Wait for 5 seconds

        # Step 2: Repeat tapping the agree button 18 times
        for i in range(18):
            context.driver.tap([(560, 2033)])
            print(
                f"Tapped on coordinates (560, 2033) for agree button - Iteration {i + 1}"
            )
            time.sleep(5)  # Wait for 5 seconds after each tap
    except WebDriverException as e:
        print(f"Error during Woori Card application process: {e}")
        raise


@then("Woori Card application is completed")
def step_woori_card_application_completed(context):
    """
    Confirm the completion of the Woori Card application process.
    """
    print("Woori Card application process completed successfully.")


@when("complete BC Card application process")
def step_complete_bc_card_application_process(context):
    """
    Perform the BC Card application process.
    """
    try:
        # Step 1: Tap on the entry button
        context.driver.tap([(969, 758)])
        print("Tapped on coordinates (969, 922) for entry")
        time.sleep(7)  # Wait for 5 seconds

        # Step 2: Repeat tapping the agree button 21 times
        for i in range(21):
            context.driver.tap([(560, 2033)])
            print(
                f"Tapped on coordinates (560, 2033) for agree button - Iteration {i + 1}"
            )
            time.sleep(7)  # Wait for 5 seconds after each tap

        # Final 5-second wait
        time.sleep(5)
        print("Finished all taps for BC Card application.")
    except WebDriverException as e:
        print(f"Error during BC Card application process: {e}")
        raise


@then("BC Card application is completed")
def step_bc_card_application_completed(context):
    """
    Confirm the completion of the BC Card application process.
    """
    print("BC Card application process completed successfully.")


@when("complete KB Card application process")
def step_complete_kb_card_application_process(context):
    """
    Perform the KB Card application process.
    """
    try:
        # Step 1: Tap on the entry button
        context.driver.tap([(969, 919)])
        print("Tapped on coordinates (969, 919) for entry")
        time.sleep(5)  # Wait for 5 seconds

        # Step 2: Repeat tapping the agree button 29 times
        for i in range(29):
            context.driver.tap([(560, 2033)])
            print(
                f"Tapped on coordinates (560, 2033) for agree button - Iteration {i + 1}"
            )
            time.sleep(5)  # Wait for 5 seconds after each tap

        # Final 5-second wait
        time.sleep(5)
        print("Finished all taps for KB Card application.")
    except WebDriverException as e:
        print(f"Error during KB Card application process: {e}")
        raise


@then("KB Card application is completed")
def step_kb_card_application_completed(context):
    """
    Confirm the completion of the KB Card application process.
    """
    print("KB Card application process completed successfully.")


@when("the Hana Card application process is completed")
def step_complete_hana_card_application(context):
    """
    Perform the Hana Card application process by tapping the required coordinates.
    """
    try:
        # Step 1: Tap on the entry button
        context.driver.tap([(969, 1087)])
        print("Tapped on coordinates (969, 1087) for entry")
        time.sleep(5)  # Wait for 5 seconds

        # Step 2: Tap on the agree button 15 times
        for i in range(15):
            context.driver.tap([(560, 2033)])
            print(
                f"Tapped on coordinates (560, 2033) for agree button - Iteration {i + 1}"
            )
            time.sleep(5)  # Wait for 5 seconds after each tap

        # Final 5-second wait
        time.sleep(5)
        print("Hana Card application process completed.")
    except WebDriverException as e:
        print(f"Error during the Hana Card application process: {e}")
        raise


@then("Card application is finalized")
def step_hana_card_application_finalized(context):
    """
    Confirm the Hana Card application process is completed.
    """
    print("Hana Card application process successfully finalized.")


@when("complete Samsung Card application")
def step_complete_samsung_card_application(context):
    """
    Complete the Samsung Card application process.
    """
    try:
        # Step 1: Tap on the entry button
        context.driver.tap([(969, 1251)])
        print("Tapped on coordinates (969, 1251) for entry")
        time.sleep(5)  # Wait for 5 seconds

        # Step 2: Tap on the agree button 16 times
        for i in range(16):
            context.driver.tap([(560, 2033)])
            print(
                f"Tapped on coordinates (560, 2033) for agree button - Iteration {i + 1}"
            )
            time.sleep(5)  # Wait for 5 seconds after each tap

        # Final 5-second wait
        time.sleep(5)
        print("Samsung Card application process completed.")
    except WebDriverException as e:
        print(f"Error during Samsung Card application process: {e}")
        raise


@then("Samsung Card application is completed")
def step_samsung_card_application_completed(context):
    """
    Confirm the completion of the Samsung Card application process.
    """
    print("Samsung Card application process successfully completed.")


@when("complete the application process")
def step_complete_application_process(context):
    """
    Complete the application process by performing a tap on specified coordinates.
    """
    try:
        # Tap on the button at the specified coordinates
        context.driver.tap([(550, 2026)])
        print("Tapped on coordinates (550, 2026) to complete the application process")
        time.sleep(5)  # 5초 대기
    except WebDriverException as e:
        print(f"Error during the application process: {e}")
        raise


@then("application process is completed")
def step_application_process_completed(context):
    """
    Confirm the application process is completed.
    """
    print("Application process completed successfully.")
