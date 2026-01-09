from playwright.sync_api import Page
from utils.logger import logger
from utils.config import config

class BasePage:
    def __init__(self, page: Page):
        self.page = page
        self.timeout = config.get('timeout', 30000)
    
    def navigate(self, url: str):
        """导航到指定URL"""
        logger.info(f"导航到: {url}")
        self.page.goto(url, timeout=self.timeout)
    
    def click(self, locator: str, **kwargs):
        """点击元素"""
        logger.info(f"点击元素: {locator}")
        self.page.locator(locator).click(timeout=self.timeout, **kwargs)
    
    def fill(self, locator: str, value: str, **kwargs):
        """填充文本"""
        logger.info(f"填充元素: {locator}, 值: {value}")
        self.page.locator(locator).fill(value, timeout=self.timeout, **kwargs)
    
    def get_text(self, locator: str, **kwargs) -> str:
        """获取元素文本"""
        text = self.page.locator(locator).text_content(timeout=self.timeout, **kwargs)
        logger.info(f"获取元素文本: {locator}, 文本: {text}")
        return text
    
    def is_visible(self, locator: str, **kwargs) -> bool:
        """检查元素是否可见"""
        visible = self.page.locator(locator).is_visible(timeout=self.timeout, **kwargs)
        logger.info(f"检查元素可见性: {locator}, 结果: {visible}")
        return visible
    
    def wait_for_url(self, url: str, **kwargs):
        """等待URL变化"""
        logger.info(f"等待URL: {url}")
        self.page.wait_for_url(url, timeout=self.timeout, **kwargs)
    
    def wait_for_selector(self, locator: str, **kwargs):
        """等待元素出现"""
        logger.info(f"等待元素: {locator}")
        self.page.wait_for_selector(locator, timeout=self.timeout, **kwargs)
    
    def get_title(self) -> str:
        """获取页面标题"""
        title = self.page.title()
        logger.info(f"获取页面标题: {title}")
        return title