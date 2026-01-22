# features/big/big03_change_previous_transaction_and_business_status_on_home_screen.feature

Feature: App actions and UI interactions
  As a QA engineer
  I want to test various app actions and UI interactions
  So that I can ensure the app works as expected

  Scenario: Click on a specified TextView and wait
    Given launched app big2
    When click on the specified TextView and wait
    Then the operation completes successfully

  Scenario: Perform Print action and wait
    Given launched app big2
    When click on the Print button for action and wait
    Then the operation completes successfully

  Scenario: Perform Refund action and Confirm
    Given launched app big2
    When click on the Refund button for action and wait
    When click on the Confirm button for action and wait
    Then the operation completes successfully

  Scenario: Move to the home screen using ADB
    Given launched app big2
    When move to home screen
    Then the operation completes successfully

  Scenario: Tap on the close button at specified coordinates
    Given launched app big2
    When click on close button at coordinates and wait
    When click on the Confirm button and wait for 5 seconds
    Then the operation completes successfully

  Scenario: Click on the Confirm button and wait
    Given launched app big2
    When tap on business status coordinates and wait
    When click on the Confirm button and wait
    Then the operation completes successfully