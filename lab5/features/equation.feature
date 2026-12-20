Feature: Real roots of a biquadratic equation

  Scenario: Four real roots
    Given coefficients 1, -5, 4
    When I solve the equation
    Then discriminant is 9
    And roots are -2, -1, 1, 2

  Scenario: Zero discriminant
    Given coefficients 1, -2, 1
    When I solve the equation
    Then discriminant is 0
    And roots are -1, 1

  Scenario: No real roots
    Given coefficients 1, 0, 1
    When I solve the equation
    Then discriminant is -4
    And there are no roots
