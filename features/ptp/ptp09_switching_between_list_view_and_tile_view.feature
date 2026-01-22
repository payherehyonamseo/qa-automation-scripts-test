# features/ptp/ptp09_switching_between_list_view_and_tile_view.feature

Feature: Compare Grid View and List View
  Test the visual differences between grid view and list view.

  Scenario: Capture and compare Grid View and List View
    Given lunched app terminal9
    When select the product_tab3
    And navigate to grid view and capture screen
    And navigate to list view, capture screen and compare
    Then screen comparison should pass if views are different