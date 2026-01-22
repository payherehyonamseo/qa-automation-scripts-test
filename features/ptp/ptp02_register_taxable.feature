# features/ptp/ptp02_register_taxable.feature

Feature: VAT Calculation in Cash Payment
  Testing the flow of entering an amount and verifying the VAT calculation during a cash payment.

  Scenario: Verify VAT is 9 after completing a cash payment
    Given lunched app terminal2
    When click '100' on the keypad
    And click the payment button
    And click the cash payment button
    And click the complete payment button
    Then verify VAT is 9 and pass