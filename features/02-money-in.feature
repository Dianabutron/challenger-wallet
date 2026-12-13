# Epic 2 — Money in
# Case: A challenger mobile wallet for Bolivia (independent product exercise)

Feature: Money in
  Money that arrives in the wallet is visible at once, so the user never
  has to wonder whether it arrived.

  # US-03 · FR-05, FR-18 · NFR-13
  Scenario: A user tops up the wallet from a bank transfer
    Given my wallet balance is BOB 200
    When a bank transfer of BOB 500 to my wallet is settled
    Then my balance shows BOB 700
    And within 5 seconds I receive a notification with the amount, the sender and my new balance

  # US-04 · FR-06
  Scenario: A user receives a QR payment from another wallet
    Given I have shown my payment QR code
    When someone pays BOB 35 by scanning it from any wallet or bank app
    Then my balance increases by BOB 35
    And I receive a notification with the amount and the payer's name
