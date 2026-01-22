# features/big/big05_sales_detail_functions.feature

Feature: Validate sales detail functionality

  Scenario: Validate the TextView element in sales detail
    Given launched app big4
    When execute_keyevent_132_and_validate_xpath
    Then validation is completed for the TextView element