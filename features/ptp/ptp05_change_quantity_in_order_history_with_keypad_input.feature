# features/ptp/ptp05_change_quantity_in_order_history_with_keypad_input.feature

Feature: Edit Quantity and Verify Total Amount
  Test the functionality of editing the quantity field and verifying the total amount.

  Scenario: Set quantity to 99 and verify total amount is 9900
    Given lunched app terminal5
    When Precondition: 100 are added to the order history2
    And Delete ‘1’ in the quantity field and enter ‘99’
    And set the quantity field to 99
    Then The TextView should display 9900