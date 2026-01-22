# features/ptp/ptp12_business_opening_and_closing.feature

Feature: Business Operations and Payment Flow

  Scenario: Verify business operations and product payment process
    Given lunched app terminal12
    When click on the 'more' tab
    And Business Opening and Closing
    And click on the business closing button
    And select the product_tab5
    And select an arbitrary product
    And select the payment button
    And select the business opening button
    Then verify '영업이 시작되었습니다.' toast message appears