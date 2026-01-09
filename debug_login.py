import sys
import os
from playwright.sync_api import sync_playwright

# 添加项目根目录到Python路径
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from utils.config import config

# 获取配置信息
base_url = config.get('base_url')
username = config.get('login.username')
password = config.get('login.password')

print(f"配置信息：")
print(f"- 基础URL: {base_url}")
print(f"- 用户名: {username}")
print(f"- 密码: {password}")

with sync_playwright() as p:
    # 启动浏览器，显示界面，放慢速度便于观察
    browser = p.chromium.launch(headless=False, slow_mo=1000)
    context = browser.new_context()
    page = context.new_page()
    
    # 访问登录页面
    login_url = f"{base_url}/login"
    print(f"\n访问登录页面: {login_url}")
    page.goto(login_url)
    
    # 查看页面标题和URL
    print(f"页面标题: {page.title()}")
    print(f"当前URL: {page.url}")
    
    # 等待页面加载
    page.wait_for_load_state("load")
    
    # 检查页面元素
    print(f"\n检查页面元素:")
    
    # 查找所有输入框
    inputs = page.locator("input").all()
    print(f"找到 {len(inputs)} 个输入框")
    for i, input_elem in enumerate(inputs):
        input_type = input_elem.get_attribute("type")
        input_id = input_elem.get_attribute("id")
        input_name = input_elem.get_attribute("name")
        placeholder = input_elem.get_attribute("placeholder")
        print(f"  输入框 {i+1}: type='{input_type}', id='{input_id}', name='{input_name}', placeholder='{placeholder}'")
    
    # 查找所有按钮
    buttons = page.locator("button").all()
    print(f"找到 {len(buttons)} 个按钮")
    for i, button in enumerate(buttons):
        text = button.text_content().strip()
        button_type = button.get_attribute("type")
        print(f"  按钮 {i+1}: type='{button_type}', text='{text}'")
    
    # 尝试登录
    print(f"\n尝试登录:")
    
    # 填写用户名
    username_input = page.locator("input[type='text']").nth(0)
    if username_input.is_visible():
        print(f"填写用户名: {username}")
        username_input.fill(username)
    else:
        print("用户名输入框不可见")
    
    # 填写密码
    password_input = page.locator("input[type='password']")
    if password_input.is_visible():
        print(f"填写密码: {password}")
        password_input.fill(password)
    else:
        print("密码输入框不可见")
    
    # 查找登录按钮
    login_button = page.locator("button:has-text('快速登录')")
    if login_button.is_visible():
        print(f"点击登录按钮")
        login_button.click()
        
        # 等待页面跳转
        print("等待页面跳转...")
        page.wait_for_timeout(5000)  # 等待5秒
        
        # 检查跳转后的URL
        print(f"跳转后URL: {page.url}")
        print(f"跳转后标题: {page.title()}")
        
        # 检查是否有错误提示
        error_elements = page.locator(".error, .error-message, .message.error").all()
        if error_elements:
            print(f"找到错误提示: {error_elements[0].text_content().strip()}")
        else:
            print("未找到错误提示")
    else:
        print("登录按钮不可见")
        # 尝试查找所有按钮文本
        print("所有按钮文本:")
        for button in buttons:
            text = button.text_content().strip()
            if text:
                print(f"  - '{text}'")
    
    # 保存页面截图
    screenshot_path = os.path.join(os.path.dirname(__file__), "login_screenshot.png")
    page.screenshot(path=screenshot_path)
    print(f"\n页面截图已保存到: {screenshot_path}")
    
    # 等待用户输入，便于观察
    input("\n按回车键关闭浏览器...")
    
    browser.close()