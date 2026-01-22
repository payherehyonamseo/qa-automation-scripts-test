# features/pha/pha_02_card_company_application_agreement.feature

Feature: Non-face-to-face service and representative information
  As a user, I want to agree to non-face-to-face service terms, enter my representative's name,
  and input the birth date to complete the process.

  Scenario: Agree to non-face-to-face terms and input details
    Given launched app payhere2
    When agree to use non-face-to-face service
    Then scroll to the bottom of the screen
    When agree to the non-face-to-face terms of service
    And enter representative's name
    And tap_input_birth_date
    When input and verify phone number
    When enter business name and registration number
    When input business place information
    When finalize information input