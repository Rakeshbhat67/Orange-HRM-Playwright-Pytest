# pages/login_page.py
class LoginPage:
    def __init__(self, page):
        self.page = page
        self.username = "//input[@placeholder='Username']"
        self.password = "//input[@placeholder='Password']"
        self.login_btn = "//button[normalize-space()='Login']"

    def login(self, user, pwd):
        self.page.wait_for_selector(self.username)
        self.page.fill(self.username, user)
        self.page.fill(self.password, pwd)
        self.page.click(self.login_btn)