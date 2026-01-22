# features/pha/pha_03_card_merchant_registration.feature

Feature: Card Application Process Automation
  Automated steps to complete various card applications using Appium.

  Scenario: Complete Card Merchant Application
    Given launched app payhere3
    When complete card merchant application
    Then card merchant application is completed

  Scenario: Complete Woori Card Application
    Given launched app payhere3
    When complete Woori Card application process
    Then Woori Card application is completed

  Scenario: Complete BC Card Application
    Given launched app payhere3
    When complete BC Card application process
    Then BC Card application is completed

  Scenario: Complete KB Card Application
    Given launched app payhere3
    When complete KB Card application process
    Then KB Card application is completed

  Scenario: Complete Hana Card Application
    Given launched app payhere3
    When the Hana Card application process is completed
    Then Card application is finalized

  Scenario: Complete Samsung Card Application
    Given launched app payhere3
    When complete Samsung Card application
    Then Samsung Card application is completed
    When complete the application process
    Then application process is completed