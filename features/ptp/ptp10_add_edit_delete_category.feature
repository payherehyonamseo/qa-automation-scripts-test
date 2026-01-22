# features/ptp/ptp10_add_edit_delete_category.feature

Feature: Product Category Management
  This feature tests adding, editing, and deleting product categories.

  Scenario: Add and Edit Product Category
    Given lunched app terminal10
    When select the product_tab4
    And Select the Add Category button
    And input text '테스트ENG123' into et_name field
    And click on the save button
    And long press on the specified coordinates for 2 seconds
    And input text 'edit테스트987' into et_name field
    And click on the save button2

  Scenario: Delete Product Category
    Given lunched app terminal10
    When select the product_tab4
    And long press on the specified coordinates for 2 seconds2
    And click on the delete button
    And click on the confirm button