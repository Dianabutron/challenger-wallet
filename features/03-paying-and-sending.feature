# Epic 3 — Paying and sending
# Case: A challenger mobile wallet for Bolivia (independent product exercise)

Feature: Paying and sending
  Paying is fast; sending larger amounts out of the wallet is safe and clear.

  # US-05 · FR-08, FR-04 · NFR-09
  Scenario: A user pays at a store by QR
    Given my balance is BOB 300
    When I scan a store's interoperable QR code
    And I confirm a payment of BOB 48
    And I authorize it with my fingerprint
    Then the payment is sent
    And my balance shows BOB 252
    And I see a receipt I can share

  # US-06 · FR-11 · NFR-10
  Rule: Top-ups up to BOB 20 skip the second factor; larger ones do not

    Scenario: A user tops up a phone line with BOB 20
      Given my balance is BOB 100
      When I top up my phone line with BOB 20
      Then the top-up completes without a second authentication factor
      And my balance shows BOB 80

    Scenario: A user tops up a phone line with BOB 50
      Given my balance is BOB 100
      When I top up my phone line with BOB 50
      Then I am asked to authorize it with my second factor
      And the top-up completes only after I authorize it

  # US-07 · FR-10 · NFR-09
  Scenario: A user sends money to a new bank account for the first time
    Given my balance is BOB 2,000
    And the recipient's bank account is not among my saved beneficiaries
    When I enter the recipient's bank and account number
    And I enter an amount of BOB 1,500
    Then I see the recipient's name as registered at the bank before I confirm
    And I must authorize adding the beneficiary with my second factor
    And I must authorize the transfer with my second factor
    And I see a receipt with the date, the amount and a transaction number
