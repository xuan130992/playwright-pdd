from pytest_bdd import scenarios, given, when, then
import pytest
from playwright.sync_api import Page
from tests.pages.partners.login.login_page import LoginPage



scenarios ("../../../features/partners/login/login.feature")


@pytest.fixture()
def login(page:Page):
    return LoginPage(page)
@given("I go to partners login page")
def i_go_to_partner_login_page(login):
    login.goto_base_url()
    
@when("I click Login button")
def I_click_Login_button(login):
    login.click_to_login1_button()
@when("I input valid username")
def I_input_valid_username(login,username):
    login.input_username(username)
@when("I input valid password")
def input_password(login,password):
    login.input_password(password)
    
@when("I click login button")
def lick_login2_button(login):
    login.click_to_login2_button()

@then("I verify that login successful")
def verify_login_successful(login):
    login.verif_login_successful()


print(f"Username fixture loaded: {username}")


