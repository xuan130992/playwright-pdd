from tests.pages.partners.login.base_page import Base

from playwright.sync_api import ElementHandle ,Page
from playwright.sync_api import expect
class LoginPage(Base):

    @property
    def login1_btn(self)->ElementHandle:
        return self.page.locator('(//*[@class="login"])[3]')

    @property
    def username_input(self) -> ElementHandle:
        return self.page.locator("//input[@id='user_id']")

    @property
    def password_input(self) -> ElementHandle:
        return self.page.locator("//input[@id='user_pwd']")

    @property
    def login2_btn(self) -> ElementHandle:
        return self.page.locator("//*[@id='btn-login']")

    @property
    def alert_sms(self) -> ElementHandle:
        return self.page.locator("//*[text()='Check your ID or password.']")

    @property
    def logo_partner(self) -> ElementHandle:
        return self.page.locator("//*[@id='logo']")

    def goto_base_url(self):
        self.page.goto(self.url)

    def click_to_login1_button(self):
        self.login1_btn.click()

    def input_username(self, username): 
        self.username_input.fill(username)

    def input_password(self, password):
        self.password_input.fill(password)

    def click_to_login2_button(self):
        self.login2_btn.click()

   
    def verify_login_failed(self):
        expect(self.alert_sms).to_be_visible

    def verif_login_successful(self):
        expect(self.logo_partner).to_be_visible

    