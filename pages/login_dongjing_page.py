import sys
import os

# 添加项目根目录到Python路径，确保能正确导入utils模块
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from playwright.sync_api import Page
from utils.config import config

class LoginPage:
    def __init__(self, page: Page):
        self.page = page
        self.base_url = config.get('base_url')
        # --- 1. 定义页面元素 (Element Locators) ---
        # 将来如果前端改了ID，我们只需要改这里，不用改测试用例
        # 从实际页面结构看，登录页面有用户名、密码和验证码输入框
        self.username_input = page.locator("input[type='text']").nth(0)  # 用户名输入框（第一个文本输入框）
        self.password_input = page.locator("input[type='password']")      # 密码输入框
        self.login_button = page.locator("button:has-text('快速登录')")    # 登录按钮（根据文本定位）
        self.error_message = page.locator(".error")                      # 错误提示信息

    # --- 2. 定义页面操作 (Page Actions) ---
    # 封装成方法，测试用例只需要调用方法，不需要知道具体怎么操作
    def navigate(self, url):
        """访问登录页"""
        self.page.goto(url)

    def navigate_to_login(self):
        """导航到登录页面"""
        full_url = f"{self.base_url}/login"
        self.navigate(full_url)

    def input_username(self, username):
        """输入用户名"""
        # 确保是字符串类型
        self.username_input.fill(str(username))

    def input_password(self, password):
        """输入密码"""
        # 确保是字符串类型
        self.password_input.fill(str(password))

    def click_login(self):
        """点击登录按钮"""
        self.login_button.click()

    def get_error_message(self):
        """获取错误提示文本"""
        return self.error_message.text_content()

    def is_login_failed(self) -> bool:
        """检查登录是否失败（错误信息是否显示）"""
        return self.error_message.is_visible()

    def is_login_page_displayed(self) -> bool:
        """检查登录页面是否正确显示"""
        return self.username_input.is_visible() and self.password_input.is_visible() and self.login_button.is_visible()
    
    def get_title(self):
        """获取页面标题"""
        return self.page.title()

    # --- 3. 业务流封装 (可选) ---
    # 如果登录逻辑很复杂，也可以封装一个完整的登录方法
    def login(self, username, password):
        """执行登录操作（注意：实际页面可能需要验证码，这里简化处理）"""
        self.input_username(username)
        self.input_password(password)
        self.click_login()