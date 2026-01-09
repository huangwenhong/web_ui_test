import pytest
from playwright.sync_api import sync_playwright

# 定义一个 pytest fixture，作用域为会话级别
@pytest.fixture(scope="session")
def browser():
    """
    浏览器fixture，测试后保持浏览器打开以便调试
    - 不自动关闭浏览器和Playwright进程
    - 测试完成后用户可以继续使用浏览器进行调试
    - 需要手动关闭浏览器窗口
    """
    p = sync_playwright().start()
    # 启动浏览器 (headless=False 可以看到界面)
    browser = p.chromium.launch(
        headless=False, 
        slow_mo=1000
    )
    # 创建浏览器上下文，使用默认窗口大小，不强制放大
    context = browser.new_context()
    page = context.new_page()
    
    # 使用JavaScript实现浏览器全屏显示
    page.evaluate("() => document.documentElement.requestFullscreen()")
    
    yield page  # 将 page 对象传递给测试用例
    
    # 测试完成后不关闭浏览器和Playwright进程
    # 用户可以继续使用浏览器进行调试
    # 手动关闭浏览器窗口即可
    # 注意：这会导致Playwright进程在后台运行，所有测试完成后需要手动关闭
    print("\n测试完成！浏览器保持打开状态，可继续调试。")
    print("完成调试后，请手动关闭浏览器窗口。")

# 重命名为page，保持与测试用例一致
@pytest.fixture(scope="session")
def page(browser):
    """页面对象fixture，直接使用browser fixture返回的page对象"""
    return browser