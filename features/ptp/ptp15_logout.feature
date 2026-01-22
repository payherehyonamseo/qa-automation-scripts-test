# features/ptp/ptp15_logout.feature

Feature: User Logout and Confirmation

  Scenario: Logout from the app and verify the process
    Given lunched app terminal15
    When click on the 'more' tab4
    And select logout button
    And click on the confirm button2
    And check for '바로 시작하기' text and verify presence
    Then the logout scenario completes successfully