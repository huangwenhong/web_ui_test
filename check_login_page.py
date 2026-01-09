from playwright.sync_api import sync_playwright
from utils.config import config

# 获取基础URL
base_url = config.get('base_url')
login_url = f"{base_url}/login"

with sync_playwright() as playwright:
    browser = playwright.chromium.launch(headless=False)
    page = browser.new_page()
    
    print(f"访问URL: {login_url}")
    page.goto(login_url)
    
    print("\n页面标题:")
    print(page.title())
    
    print("\n页面URL:")
    print(page.url)
    
    print("\n页面HTML内容（前2000字符）:")
    html = page.content()
    print(html[:2000])
    
    # 尝试查找登录相关元素
    print("\n尝试查找登录元素:")
    
    # 查找用户名输入框
    username_inputs = page.locator("input[type='text']").all()
    print(f"找到 {len(username_inputs)} 个文本输入框")
    
    # 查找密码输入框
    password_inputs = page.locator("input[type='password']").all()
    print(f"找到 {len(password_inputs)} 个密码输入框")
    
    # 查找提交按钮
    submit_buttons = page.locator("button[type='submit']").all()
    print(f"找到 {len(submit_buttons)} 个提交按钮")
    
    # 查找所有按钮
    all_buttons = page.locator("button").all()
    print(f"找到 {len(all_buttons)} 个按钮")
    for i, button in enumerate(all_buttons):
        text = button.text_content().strip()
        print(f"  按钮 {i+1}: '{text}'")
    
    browser.close()