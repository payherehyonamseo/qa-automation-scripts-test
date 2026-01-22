# features/pha/pha_01_non_face_to_face_initial_personal_information_input.feature

Feature: PayHere App Workflow
  As a user
  I want to test the PayHere app
  So that I can verify its core functionalities work as expected

  Scenario: Select a Non-Member Store
    Given launched app payhere
    When click the Start button
    And tap the coordinate and input the text "서효남"
    And click the confirm button
    And tap initial coordinate and input Korean National ID Number code
    And input phone number and save information
    And enter OTP from SMS
    And create a store
    Then select a non-member-store