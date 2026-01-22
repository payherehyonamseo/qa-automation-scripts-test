# features/ptp/ptp08_add_edit_delete_product.feature

Feature: Manage Products
  Test the functionality of adding, editing, and deleting products.

  Scenario: Add a new product
    Given lunched app terminal8
    When select the product_tab2
    And Select the 'Add Product' button by tapping on the coordinates
    And add a new product with name 'Test 상품추가 123' and price '1120'

  Scenario: Edit an existing product
    Given lunched app terminal8
    When select the product_tab2
    And long press on the product to edit
    And edit a new product with name 'Test 상품수정 456' and price '2235'

  Scenario: Delete a product
    Given lunched app terminal8
    When select the product_tab2
    And Edit product for deletion
    And Select the Delete Button and Confirm