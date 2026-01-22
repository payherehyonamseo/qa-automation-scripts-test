# features/ptp/ptp01_add_remove_amount_on_numberpad.feature

Feature: App terminal and keypad functionality tests

  Scenario: Verify app launch and TextView display
    Given lunched app terminal
    Then The TextView should display '셀러 연결'

  Scenario: Keypad sequence and value checks
    Given lunched app terminal
    When click to keypad sequence
    And I retrieve and compare numbers from EditText and TextView
    And click to '+'
    And I check the value of TextView
    Then the value should be 1

  Scenario: Cancel input and verify TextView reset
    Given lunched app terminal
    When click to keypad sequence
    And click to cancel
    And I retrieve and compare numbers from "EditText and "TextView2"
    Then I close the app