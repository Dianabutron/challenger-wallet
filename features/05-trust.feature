# Epic 5 — Trust
# Case: A challenger mobile wallet for Bolivia (independent product exercise)

Feature: Trust
  The user always knows what they can do, what happened, and how to fix a mistake.

  # US-10 · FR-16, FR-02
  Scenario: A user checks how much they can still move today
    Given my account is at the basic tier
    And I have already sent BOB 1,200 today
    When I open the limits screen
    Then I see how much I can still send today and this month
    And I see what I need to do to reach the next tier and its limits

  # US-11 · FR-20
  Scenario: A user reports a transfer sent to the wrong person
    Given I sent BOB 300 to a wrong phone number 10 minutes ago
    When I open that transaction and choose "Report a problem"
    And I select "I sent it to the wrong person"
    Then a claim is created with a reference number
    And I can see the claim's status and the expected response time
    And I am notified each time the status changes

  # US-12 · FR-19
  Scenario: A user freezes the wallet after losing their phone
    Given I have lost the phone registered to my wallet
    When I sign in from another device with my ID and password
    And I choose "Freeze my wallet"
    Then no payment or transfer can be made from my wallet
    And money can still be received
    And I see how to unfreeze it once I recover the phone or register a new one

  # US-13 · NFR-11
  Scenario: A session ends while the user is reading the bill summary
    Given I am reading my monthly bill summary
    When 60 seconds pass without any activity
    Then my session ends
    And the summary stays on screen with amounts hidden
    And I am asked to authenticate only when I try to act or reveal amounts
