from playwright.sync_api import Page
from utils.config import config

class DashboardPage:
    def __init__(self, page: Page):
        self.page = page
        self.base_url = config.get('base_url')
        # --- 1. 定义页面元素 (Element Locators) ---
        # 将来如果前端改了ID，我们只需要改这里，不用改测试用例
        self.logout_button = page.locator("#logout-button")          # 登出按钮
        self.welcome_message = page.locator(".welcome-message")     # 欢迎信息
        self.dashboard_title = page.locator(".dashboard-title")     # 首页标题
        self.user_profile = page.locator(".user-profile")           # 用户头像

    # --- 2. 定义页面操作 (Page Actions) ---
    # 封装成方法，测试用例只需要调用方法，不需要知道具体怎么操作
    def is_dashboard_displayed(self) -> bool:
        """检查首页是否正确显示"""
        return self.dashboard_title.is_visible() and self.user_profile.is_visible()
    
    def get_welcome_message(self) -> str:
        """获取欢迎信息"""
        return self.welcome_message.text_content()
    
    # def logout(self):
    #     """执行登出操作"""
    #     self.logout_button.click()
    
    # def is_logout_successful(self) -> bool:
    #     """检查登出是否成功"""
    #     # 这里可以根据实际情况调整，比如检查URL是否回到登录页
    #     return self.page.url == f"{self.base_url}/login"
    
    def get_dashboard_title(self) -> str:
        """获取首页标题"""
        return self.dashboard_title.text_content()
    
    def wait_for_dashboard(self):
        """等待首页加载完成"""
        self.dashboard_title.wait_for()
    
    def is_user_profile_visible(self) -> bool:
        """检查用户头像是否可见"""
        return self.user_profile.is_visible()