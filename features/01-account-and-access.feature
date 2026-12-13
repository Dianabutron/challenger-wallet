# Epic 1 — Account and access
# Case: A challenger mobile wallet for Bolivia (independent product exercise)

Feature: Account and access
  The wallet opens accounts only for verified people and protects every
  payment with two factors, without making payments slow.

  # US-01 · FR-01, FR-02 · NFR-01
  Rule: An account is usable only after identity is verified

    Scenario: A new user signs up with a valid ID and selfie
      Given I have downloaded the wallet and entered my mobile number
      And I have confirmed my number with the code sent by SMS
      When I photograph both sides of my national ID
      And I take a selfie that matches the ID photo
      Then my identity is verified
      And my account is linked to my full name, ID number and mobile number
      And my account starts at the basic tier with its limits shown on screen

    Scenario: The selfie does not match the ID
      Given I am signing up and have photographed my ID
      When I take a selfie that does not match the ID photo
      Then I see that verification failed and why
      And I can try again up to 3 times
      And no account is created until verification succeeds

  # US-02 · FR-04 · NFR-09
  Rule: Every payment order needs a second, single-use factor

    Scenario: A user authorizes a payment with the device-bound key
      Given I am signed in on the phone I registered
      And I have enabled biometric unlock
      When I confirm a payment
      Then the app asks for my fingerprint or face
      And a single-use authorization is generated on the device
      And I am not asked to type any code

    Scenario: The device-bound key is not available
      Given I am signed in on a phone without biometric unlock enabled
      When I confirm a payment
      Then I receive a single-use code by SMS
      And the payment completes only after I enter that code
