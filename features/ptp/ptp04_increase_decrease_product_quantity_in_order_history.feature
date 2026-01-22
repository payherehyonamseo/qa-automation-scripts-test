# features/ptp/ptp04_increase_decrease_product_quantity_in_order_history.feature

Feature: Manage Order History and Adjust Total Amount
  Test the app's ability to add items to order history and adjust the total amount.

  Scenario: Add items to order history and verify total amount adjustment
    Given lunched app terminal4
    When Precondition: 100 and 200 are added to the order history
    And Enter the order history tab
    And Selecting an order item activates the area
    And click the '+' button to increase the total amount
    Then The total amount should be 200
    When click the '-' button to decrease the total amount
    Then The total amount should be 100