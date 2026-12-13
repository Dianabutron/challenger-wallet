# Epic 4 — Keeping and managing money
# Case: A challenger mobile wallet for Bolivia (independent product exercise)

Feature: Keeping and managing money
  The wallet holds money the user is keeping, not only money they are spending,
  and keeps track of the household's bills.

  # US-08 · FR-12
  Scenario: A user moves money into a savings pocket
    Given my spending balance is BOB 1,200
    And I have a savings pocket called "Rent"
    When I move BOB 800 into "Rent"
    Then my spending balance shows BOB 400
    And "Rent" shows BOB 800
    And money in "Rent" cannot be spent by QR until I move it back

  # US-09 · FR-13, FR-14
  Scenario: A user is reminded of a bill before it is due
    Given I have saved my electricity bill with a due date on the 15th of each month
    And I have chosen to be reminded 3 days before
    When it is the 12th of the month
    Then I receive a reminder with the biller's name and the due date
    And the bill appears as pending in my monthly summary
