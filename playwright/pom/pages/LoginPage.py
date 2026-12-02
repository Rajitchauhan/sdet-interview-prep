from playwright.sync_api import Page  , expect

class LoginPage:
    def __init__(self , page:Page):
        self.page = page
        # self.base_url = self.page.goto("https://www.saucedemo.com/")
        self.username = self.page.get_by_placeholder("Username")
        self.password = self.page.get_by_placeholder("Password")
        self.login_btn = self.page.get_by_role("button" , name="Login")
        
        self.error_message = self.page.locator('[data-test="error"]')

    def login(self  , username , password):
        self.page.goto("https://www.saucedemo.com/")
        self.username.fill(username)
        self.password.fill(password)
        self.login_btn.click() 
        
        # self.error_message = self.page.locator('[data-test="error"]')