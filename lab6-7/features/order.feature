Feature: Calculate the cost of a book order

  Scenario: Pickup without discount
    Given a book order of 1000 rubles and weight 2
    And delivery is pickup
    And discount is none
    When I calculate the total
    Then the total is 1000 rubles

  Scenario: Courier without discount
    Given a book order of 1000 rubles and weight 2
    And delivery is courier
    And discount is none
    When I calculate the total
    Then the total is 1250 rubles

  Scenario: Courier with student discount
    Given a book order of 1000 rubles and weight 2
    And delivery is courier
    And discount is student
    When I calculate the total
    Then the total is 1150 rubles
