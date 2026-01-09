import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from playwright.sync_api import Page
from utils.config import config

class GrouptestLoginPage:
    def __init__(self, page: Page):
        self.page = page
        self.base_url = config.get('base_url')
        
        self.username_input = page.locator("input#username")
        self.password_input = page.locator("input#password")
        self.login_button = page.locator("button:has-text('登录')")
        self.error_message = page.locator(".error, .el-message__content")

    def navigate_to_login(self):
        self.page.goto(self.base_url)

    def input_username(self, username):
        self.username_input.fill(str(username))

    def input_password(self, password):
        self.password_input.fill(str(password))

    def click_login(self):
        self.login_button.click()

    def login(self, username, password):
        self.input_username(username)
        self.input_password(password)
        self.click_login()

    def get_error_message(self):
        return self.error_message.text_content()

    def is_login_page_displayed(self) -> bool:
        return self.username_input.is_visible() and self.password_input.is_visible()
