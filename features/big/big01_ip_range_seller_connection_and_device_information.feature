# features/big/big01_ip_range_seller_connection_and_device_information.feature

Feature: Big App Testing

  Scenario: Perform seller reconnect
    Given lunched app big
    When tap on the keypad IP element
    And tap on the confirm button
    And select seller reconnect
    And click confirm button
    And verify seller reconnect toast message
    Then move to home screen