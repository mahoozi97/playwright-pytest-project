from playwright.sync_api import Page


class LoginPage:
    def __init__(self, page: Page):
        self.page = page
        self.username = page.get_by_role("textbox", name="Username")
        self.password = page.get_by_role("textbox", name="Password")
        self.login_button = page.get_by_role("button", name="Login")

    URL = "https://opensource-demo.orangehrmlive.com/web/index.php/auth/login"

    def goto(self):
        self.page.goto(self.URL)

    def enter_username(self, username: str):
        self.username.fill(username)

    def enter_password(self, password: str):
        self.password.fill(password)

    def click_login_button(self):
        self.login_button.click()

    def login(self, username: str, password: str):
        self.goto()
        self.enter_username(username)
        self.enter_password(password)
        self.click_login_button()
