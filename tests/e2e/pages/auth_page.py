from playwright.sync_api import Page
import os
BASE_URL = os.getenv('BASE_URL','http://localhost:3000')

class AuthPage:
    def __init__(self, page: Page):
        self.page = page
    def goto(self):
        self.page.goto(f"{BASE_URL}/login")
    def login(self, email: str, password: str, remember: bool=False):

        self.page.fill('[data-testid="email"]', email)
        self.page.fill('[data-testid="password"]', password)
        if remember:
            self.page.check('[data-testid="remember-me"]')
        self.page.click('[data-testid="login-button"]')
        self.page.wait_for_selector('[data-testid="boards-list"]')
