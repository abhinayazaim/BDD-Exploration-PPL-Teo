Feature: View Grades
  In order to view my academic performance
  As a Student
  I must be able to open the Grades overview from the user menu

  Background:
    Given The Student is on the "Hebat" login page
    When The Student enters a valid username into the "Username" field
    And The Student enters a valid password into the "Password" field
    And The Student clicks the "Log in" button
    Then The Student should be redirected to the Hebat system's "Home" page

  Scenario: Successful Navigation to Grades Page from Homepage
    When The Student clicks their name in the "User Menu" to view grades
    And The Student clicks the "Grades" option from the dropdown menu
    Then The Student should be redirected to the "Grades" page
    And The Student should see the header containing their name "187231022 ABHINAYA ZAIM"