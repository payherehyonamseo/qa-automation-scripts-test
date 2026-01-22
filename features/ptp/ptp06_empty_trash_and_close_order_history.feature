# features/ptp/ptp06_empty_trash_and_close_order_history.feature

Feature: Manage and Clear Order History
  Test the functionality of adding items to the order history, clearing it,
  and verifying the appropriate message is displayed.

  Scenario: Clear order history and verify no items message
    Given lunched app terminal6
    When Precondition: 100 are added to the order history3
    And I close the order history
    And I click on the trash icon to clear the order history
    Then the order history message should indicate no items