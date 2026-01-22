# features/big/big04_payment_details_functionality.feature

Feature: Payment history and date interaction
  As a user,
  I want to execute ADB commands and interact with date elements
  So that I can verify the functionality of payment history and latest date selection


  Scenario: Execute ADB commands and validate application response
    Given launched app big3
    When execute_adb_commands_with_intervals_to_input_9000000
    When click on the ViewGroup and wait2
    And execute_adb_payments_history_and_wait
    Then the operation completes successfully2
    And select_payment_history_successfully
    When click_print_and_refund_buttons