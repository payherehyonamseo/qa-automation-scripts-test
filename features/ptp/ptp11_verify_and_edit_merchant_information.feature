# features/ptp/ptp11_verify_and_edit_merchant_information.feature

Feature: Store Information Update
  This feature tests updating store information, verifying the process, and clearing data for the next test.

  Scenario: Update Store Information
    Given lunched app terminal11
    When click on the '더보기'탭
    And click on the 'My Store Info' section
    And select store information
    And verify that both tv_offline_complete and tv_simple_pay_complete display '가입 완료'
    And input phone number and additional information and select tax-free option
    And click on the save button3
    Then verify '정보 변경이 완료되었습니다.' toast message appears
    And store information should be updated successfully

  Scenario: Clear Data for Next Test
    Given lunched app terminal11
    When click on the '더보기'탭
    And click on the 'My Store Info' section
    And select store information
    And clear all for next test scenario

