#!/usr/bin/env python3
"""
调试脚本：访问 grouptest.cpsol.net 网站，分析登录页面结构
"""

import sys
import os
from playwright.sync_api import sync_playwright

# 添加项目根目录到Python路径
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

with sync_playwright() as p:
    # 启动浏览器
    browser = p.chromium.launch(headless=False, slow_mo=1000)
    context = browser.new_context()
    page = context.new_page()
    
    # 访问登录页面
    login_url = "http://grouptest.cpsol.net/"
    print(f"访问URL: {login_url}")
    page.goto(login_url)
    
    # 查看页面信息
    print(f"\n页面标题: {page.title()}")
    print(f"当前URL: {page.url}")
    
    # 等待页面加载
    page.wait_for_load_state("load")
    
    # 检查页面元素
    print(f"\n=== 页面元素分析 ===")
    
    # 查找所有输入框
    inputs = page.locator("input").all()
    print(f"\n找到 {len(inputs)} 个输入框:")
    for i, input_elem in enumerate(inputs):
        input_type = input_elem.get_attribute("type") or "无"
        input_id = input_elem.get_attribute("id") or "无"
        input_name = input_elem.get_attribute("name") or "无"
        placeholder = input_elem.get_attribute("placeholder") or "无"
        is_visible = input_elem.is_visible()
        print(f"  输入框 {i+1}: type='{input_type}', id='{input_id}', name='{input_name}', placeholder='{placeholder}', visible={is_visible}")
    
    # 查找所有按钮
    buttons = page.locator("button").all()
    print(f"\n找到 {len(buttons)} 个按钮:")
    for i, button in enumerate(buttons):
        text = button.text_content().strip() or "无文本"
        button_type = button.get_attribute("type") or "无"
        is_visible = button.is_visible()
        print(f"  按钮 {i+1}: type='{button_type}', text='{text}', visible={is_visible}")
    
    # 查找所有链接
    links = page.locator("a").all()
    print(f"\n找到 {len(links)} 个链接:")
    for i, link in enumerate(links):
        text = link.text_content().strip() or "无文本"
        href = link.get_attribute("href") or "无"
        print(f"  链接 {i+1}: text='{text}', href='{href}'")
    
    # 查找表单元素
    forms = page.locator("form").all()
    print(f"\n找到 {len(forms)} 个表单:")
    for i, form in enumerate(forms):
        form_action = form.get_attribute("action") or "无"
        form_method = form.get_attribute("method") or "无"
        print(f"  表单 {i+1}: action='{form_action}', method='{form_method}")
    
    # 查找包含登录相关文本的元素
    print("\n查找包含登录相关文本的元素:")
    login_keywords = ["登录", "login", "用户名", "username", "密码", "password", "登 录", "LOGIN"]
    for keyword in login_keywords:
        elements = page.locator(f"text={keyword}").all()
        if elements:
            print(f"  找到包含 '{keyword}' 的元素: {len(elements)} 个")
    
    # 保存页面截图
    screenshot_path = os.path.join(os.path.dirname(__file__), "grouptest_login_page.png")
    page.screenshot(path=screenshot_path)
    print(f"\n页面截图已保存到: {screenshot_path}")
    
    # 等待用户输入
    input("\n按回车键关闭浏览器...")
    
    browser.close()