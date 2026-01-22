# features/ptp/ptp07_add_edit_delete_option_group.feature

Feature: Manage Option Groups
  Test the functionality of adding, editing, and deleting option groups.

  Scenario: Add an option group
    Given lunched app terminal7
    When select the product_tab
    And Access Option Management through Settings
    And Move to Option Management
    And Add Option Group
    And Enter text ‘Test Option Group Add 123’
    And Add Option button
    And Enter option name and price
    And select the required option
    And select the save button

  Scenario: Edit an existing option group
    Given lunched app terminal7
    When select the product_tab
    And Access Option Management through Settings
    And Move to Option Management
    And select the edit button
    And Edit Option Group
    And save after editing
    And click the confirm button

  Scenario: Delete an option group and verify it is removed
    Given lunched app terminal7
    When select the product_tab
    And Access Option Management through Settings
    And Move to Option Management
    And select the edit button2
    And select the delete button
    And select the delete option group button
    Then verify that no option group message is displayed