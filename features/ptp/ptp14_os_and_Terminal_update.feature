# features/ptp/ptp14_os_and_terminal_update.feature

Feature: Version Info and App Update Verification

  Scenario: Verify Version Info and App Update Button
    Given lunched app terminal14
    When click on the 'more' tab2
    And select '버전 정보'
    And select app update button and verify no response
    Then the scenario completes successfully

  Scenario: Verify OS Update and Response
    Given lunched app terminal14
    When check for confirm button and click cancel if present
    And select os update button and verify no response
    And tap on the update button and verify the next action
    Then the scenario completes successfully