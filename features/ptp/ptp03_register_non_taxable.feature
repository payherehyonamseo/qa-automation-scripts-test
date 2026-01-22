# features/ptp/ptp03_register_non_taxable.feature

Feature: VAT Verification in Different Business Types
  Test the app terminal3 by selecting the checkbox, changing the business type, and verifying the VAT value.

  Scenario: Verify VAT is 0 after changing business type and completing cash payment
    Given lunched app terminal3
    When I select the checkbox
    And Change Business Type
    And click '100' on the keypad2
    And click the payment button2
    And click the cash payment button2
    And click the complete payment button2
    Then verify VAT is 0 and pass
