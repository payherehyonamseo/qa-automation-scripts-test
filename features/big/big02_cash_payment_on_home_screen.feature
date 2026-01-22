# features/big/big02_cash_payment_on_home_screen.feature

Feature: ADB Command Execution with Intervals
  As a developer
  I want to test ADB commands and UI interaction
  So that I can verify the proper execution of commands and UI updates

  Scenario: Execute ADB commands sequentially with 5-second intervals
    Given lunched app big1
    When execute adb commands with intervals
    And click on the ViewGroup and wait
    And click on the print button and wait
    And click on the close button and wait