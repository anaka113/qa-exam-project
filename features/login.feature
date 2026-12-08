Feature: SauceDemo Authentication

  Background:
    Given the user opens the SauceDemo login page

  @smoke
  Scenario: Successful login with standard user
    When the user logs in with username "standard_user" and password "secret_sauce"
    Then the user should be redirected to the "Products" page

  @regression
  Scenario Outline: Unsuccessful login shows error message
    When the user logs in with username "<username>" and password "<password>"
    Then the error message "<error_message>" should be displayed

    Examples:
      | username        | password     | error_message                            |
      | locked_out_user | secret_sauce | Sorry, this user has been locked out.    |
      | invalid_user    | wrong_pass   | Username and password do not match       |