# features/pha/pha_04_complete_remote_card_application_id_verification.feature

Feature: Payhere4 App ID Verification and Address Entry
  As a user
  I want to verify ID, enter personal details, and complete the address
  So that I can test the flow for data entry in the Payhere4 app.

  Scenario: Complete ID verification, details entry, and address input
    Given launched app payhere4
    When perform ID card capture by tapping on coordinates
    And scroll to the bottom using swipe
    And enter resident registration number and wait
    And enter representative additional information and English name
    And enter email address
    And search and enter postal code and address
    Then the process is successfully completed