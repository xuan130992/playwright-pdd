Feature: This test to cover login feature 
    Scenario: Run login test case
        Given I go to partners login page 
        When I click Login button 
        When I input valid username 
        When I input valid password
        When I click login button 
        Then I verify that login successful 