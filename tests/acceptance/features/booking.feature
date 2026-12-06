Feature: Movie ticket booking
  As a cinema customer
  I want to book tickets for a movie
  So that I am guaranteed a seat, within the cinema's booking rules

  # ---------- Successful scenarios ----------

  Scenario: An adult customer books tickets successfully
    Given a movie has 20 available seats
    And a customer is 25 years old
    When the customer books 2 tickets
    Then the booking is successful
    And 18 seats remain available

  Scenario: A customer books the last remaining seats
    Given a movie has 5 available seats
    And a customer is 30 years old
    When the customer books 5 tickets
    Then the booking is successful
    And 0 seats remain available
    And the movie is sold out

  Scenario: A customer who is exactly 13 can book
    Given a movie has 10 available seats
    And a customer is 13 years old
    When the customer books 1 tickets
    Then the booking is successful
    And 9 seats remain available

  # ---------- Failure scenarios ----------

  Scenario: An underage customer cannot book tickets
    Given a movie has 20 available seats
    And a customer is 12 years old
    When the customer books 2 tickets
    Then the booking is rejected because of "underage customer"
    And 20 seats remain available

  Scenario Outline: The ticket quantity must be greater than zero
    Given a movie has 20 available seats
    And a customer is 25 years old
    When the customer books <quantity> tickets
    Then the booking is rejected because of "invalid ticket quantity"
    And 20 seats remain available

    Examples:
      | quantity |
      | 0        |
      | -3       |

  Scenario: A customer cannot book more tickets than available seats
    Given a movie has 3 available seats
    And a customer is 25 years old
    When the customer books 5 tickets
    Then the booking is rejected because of "not enough seats"
    And 3 seats remain available

  Scenario: A sold-out movie cannot accept more bookings
    Given a movie is sold out
    And a customer is 25 years old
    When the customer books 1 tickets
    Then the booking is rejected because of "sold out"
    And 0 seats remain available
