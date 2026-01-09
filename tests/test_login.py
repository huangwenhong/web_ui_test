import sys
import os
import random
from datetime import datetime

# 添加项目根目录到Python路径，确保能正确导入pages模块
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pytest  # 此处应有模块名称
from pages.login_dongjing_page import LoginPage
from utils.config import config

class TestLogin:
    def test_login_success(self, page):
        # 1. 实例化页面对象
        login_page = LoginPage(page)
        
        # 2. 执行测试步骤
        login_page.navigate_to_login()  # 访问登录页
        
        # 3. 从配置文件中获取登录信息
        username = config.get('login.username')
        password = config.get('login.password')
        
        # 4. 执行登录
        login_page.login(username, password)
        
        # 5. 登录成功后定位到左边的模块
        # 等待页面完全加载，增加等待时间
        page.wait_for_load_state('networkidle')
        page.wait_for_timeout(2000)  # 额外等待2秒，确保动态内容加载完成
        
        # 简化为只保留最好用的方式：直接定位元素并操作
        print("\n=== 开始操作市场管理模块 ===")
        
        # 获取页面URL，确认当前页面
        print(f"当前页面URL: {page.url}")
        
        # 1. 直接定位市场管理并点击展开
        market_management = page.locator("//*[contains(text(), '市场管理')]")
        market_management.wait_for(state="visible", timeout=5000)
        print("点击市场管理，展开子菜单...")
        market_management.click(timeout=2000)
        
        # 等待子菜单展开
        page.wait_for_timeout(1000)
        
        # 2. 使用索引定位客户选项并点击（第二个元素是精确匹配的"客户"）
        customers = page.locator("//*[contains(text(), '客户')]")
        customers.nth(1).wait_for(state="visible", timeout=3000)
        print("点击客户选项...")
        customers.nth(1).click(timeout=2000)
        
        # 3. 验证客户页面是否打开
        print("验证客户页面是否打开...")
        page.wait_for_load_state("networkidle")
        print(f"当前页面URL: {page.url}")
        
        # 检查URL是否包含客户管理相关路径
        if "customer" in page.url.lower():
            print("成功打开客户页面！")
        else:
            print("页面可能已打开，但URL未包含预期的客户管理路径")
        
        # 4. 点击新增客户按钮（只保留最好用的选择器）
        print("\n=== 开始新增客户流程 ===")
        print("查找并点击新增客户按钮...")
        
        # 最好用的选择器：直接根据文本"新增客户"定位
        add_customer_button = page.locator("//*[contains(text(), '新增客户')]")
        # add_customer_button.wait_for(state="visible", timeout=5000)
        add_customer_button.click(timeout=3000)
        print("点击新增客户按钮成功！")
        
        # 5. 等待新增客户弹窗出现
        print("等待新增客户弹窗出现...")
        page.wait_for_timeout(1000)  # 等待弹窗加载
        
        print("开始填写必填字段...")
        
        # 更精确地定位客户名称输入框：使用label的for属性精确定位
        print("定位客户名称输入框...")
        customer_name_input = page.locator("//label[@for='customerName']//following::input[@placeholder='请输入客户名称' and @maxlength='30'][1]")
        customer_name_input.wait_for(state="visible", timeout=1000)

        # 生成真实的客户名称（随机生成人名或公司名）
        # 扩展常见姓氏列表
        surnames = ['张', '王', '李', '赵', '刘', '陈', '杨', '黄', '周', '吴',
                   '徐', '孙', '胡', '朱', '高', '林', '何', '郭', '马', '罗',
                   '梁', '宋', '郑', '谢', '韩', '唐', '冯', '于', '董', '萧',
                   '程', '曹', '袁', '邓', '许', '傅', '沈', '曾', '彭', '吕',
                   '苏', '卢', '蒋', '蔡', '贾', '丁', '魏', '薛', '叶', '阎']
        # 扩展常见名字列表
        given_names = ['伟', '芳', '秀英', '娜', '敏', '静', '丽', '强', '磊', '军',
                      '洋', '勇', '艳', '杰', '涛', '明', '超', '秀兰', '霞', '平',
                      '刚', '桂英', '秀珍', '玉', '华', '秀荣', '文', '辉', '秀云', '梅',
                      '芳', '秀英', '娜', '敏', '静', '丽', '强', '磊', '军', '洋',
                      '勇', '艳', '杰', '涛', '明', '超', '秀兰', '霞', '平', '刚',
                      '桂英', '秀珍', '玉', '华', '秀荣', '文', '辉', '秀云', '梅', '红']
        company_prefixes = ['创新', '科技', '发展', '实业', '贸易', '电子', '机械', '建筑', '物流', '金融']
        company_industries = ['网络', '信息', '智能', '自动化', '数据', '软件', '硬件', '设备', '服务', '咨询']
        company_suffixes = ['有限公司', '股份有限公司', '科技有限公司', '发展有限公司', '实业有限公司', '贸易有限公司']
        
        # 50%概率生成人名，50%概率生成公司名
        if random.random() < 0.5:
            # 生成人名
            surname = random.choice(surnames)
            given_name = random.choice(given_names)
            customer_name = f"{surname}{given_name}"
        else:
            # 生成公司名
            prefix = random.choice(company_prefixes)
            industry = random.choice(company_industries)
            suffix = random.choice(company_suffixes)
            customer_name = f"{prefix}{industry}{suffix}"
        
        customer_name_input.fill(customer_name)
        print(f"填写客户名称: {customer_name}")
        
        # 1. 填写客户编号：前面两个随机字母加后面5个随机数字
        print("定位客户编号输入框...")
        customer_code_input = page.locator("//input[@placeholder='请输入客户编号'][1]")
        customer_code_input.wait_for(state="visible", timeout=1000)
        # 生成随机字母（大写）
        random_letters = ''.join(random.choices('ABCDEFGHIJKLMNOPQRSTUVWXYZ', k=2))
        # 生成随机数字
        random_digits = ''.join(random.choices('0123456789', k=5))
        customer_code = f"{random_letters}{random_digits}"
        customer_code_input.fill(customer_code)
        print(f"填写客户编号: {customer_code}")
        
        # 2. 填写客户简称：和客户名称一样的内容
        print("定位客户简称输入框...")
        customer_short_input = page.locator("//input[@placeholder='请输入客户简称'][1]")
        customer_short_input.wait_for(state="visible", timeout=1000)
        customer_short_input.fill(customer_name)
        print(f"填写客户简称: {customer_name}")
        
        # 3. 填写主要联系人：直接使用客户名称
        print("定位主要联系人输入框...")
        main_contact_input = page.locator("//input[@placeholder='请输入主要联系人名称'][1]")
        main_contact_input.wait_for(state="visible", timeout=1000)
        # 直接使用客户名称作为主要联系人
        main_contact_input.fill(customer_name)
        print(f"填写主要联系人: {customer_name}")
        
        # 4. 更精确地定位联系方式输入框：使用label的for属性精确定位
        print("定位联系方式输入框...")
        phone_input = page.locator("//input[@placeholder='请输入联系方式' and @maxlength='11'][1]")
        phone_input.wait_for(state="visible", timeout=1000)
        
        # 生成随机手机号码
        random_phone = f"13{random.randint(0,9)}{random.randint(10000000, 99999999)}"
        phone_input.fill(random_phone)
        print(f"填写随机联系方式: {random_phone}")
        
        # 5. 填写月需求面积：0到9999.99的范围
        print("定位月需求面积输入框...")
        area_input = page.locator("//input[@placeholder='请输入月需求面积'][1]")
        area_input.wait_for(state="visible", timeout=1000)
        # 生成0到9999.99之间的随机数，保留两位小数
        random_area = round(random.uniform(0, 9999.99), 2)
        area_input.fill(str(random_area))
        print(f"填写月需求面积: {random_area} 万平方")
        
        # 6. 填写月需求金额：0到9999.99的范围
        print("定位月需求金额输入框...")
        amount_input = page.locator("//input[@placeholder='请输入月需求金额'][1]")
        amount_input.wait_for(state="visible", timeout=1000)
        # 生成0到9999.99之间的随机数，保留两位小数
        random_amount = round(random.uniform(0, 9999.99), 2)
        amount_input.fill(str(random_amount))
        print(f"填写月需求金额: {random_amount} 万元")
        
        # 7. 选择性别：男女随机选择
        print("选择性别...")
        if random.random() < 0.5:
            # 选择男性（直接点击包含"男"文本的整个单选按钮区域）
            male_radio = page.locator("//span[contains(text(), '男')]/parent::label")
            male_radio.click(timeout=1000)
            print("选择性别: 男")
        else:
            # 选择女性（直接点击包含"女"文本的整个单选按钮区域）
            female_radio = page.locator("//span[contains(text(), '女')]/parent::label")
            female_radio.click(timeout=1000)
            print("选择性别: 女")
        
        # 8. 选择籍贯：浙江省-温州市-瓯海区
        print("选择籍贯...")
        # 直接定位籍贯输入框，使用正确的XPath语法
        native_place = page.locator("//label[contains(text(), '籍贯')]//following::input[@placeholder='请选择籍贯'][1]")
        native_place.wait_for(state="visible", timeout=1000)
        native_place.click(timeout=1000)
        print("点击籍贯下拉框成功！")
        
        # 等待级联选择器面板出现
        page.wait_for_timeout(2000)
        
        # 选择浙江省 - 使用CSS选择器定位可见元素
        print("选择浙江省...")
        zhejiang = page.locator("span:has-text('浙江省'):visible")
        zhejiang.click(timeout=1000, force=True)
        print("选择浙江省成功！")
        
        # 等待市选项加载
        page.wait_for_timeout(2000)
        
        # 选择温州市
        print("选择温州市...")
        wenzhou = page.locator("span:has-text('温州市'):visible")
        wenzhou.click(timeout=1000, force=True)
        print("选择温州市成功！")
        
        # 等待区选项加载
        page.wait_for_timeout(2000)
        
        # 选择瓯海区
        print("选择瓯海区...")
        ouhai = page.locator("span:has-text('瓯海区'):visible")
        ouhai.click(timeout=1000, force=True)
        print("选择瓯海区成功！")
        
        # 9. 选择学历：本科
        print("选择学历...")
        education = page.locator("//label[contains(text(), '学历')]//following::input[@placeholder='请选择学历'][1]")
        education.wait_for(state="visible", timeout=2000)
        education.click(timeout=1000)
        page.wait_for_timeout(1000)
        # 选择本科
        page.evaluate('''() => {
            const options = document.querySelectorAll('.el-select-dropdown__item');
            for (let option of options) {
                if (option.textContent.includes('本科')) {
                    option.click();
                    return true;
                }
            }
            return false;
        }''')
        print("选择学历：本科")
        
        # 10. 选择跟单员：吴伟
        print("选择跟单员...")
        merchandiser = page.locator("//input[@placeholder='请选择跟单员'][1]")
        merchandiser.wait_for(state="visible", timeout=2000)
        merchandiser.click(timeout=1000)
        page.wait_for_timeout(1000)
        # 使用JavaScript选择吴伟
        page.evaluate('''() => {
            const options = document.querySelectorAll('.el-select-dropdown__item');
            for (let option of options) {
                if (option.textContent.includes('吴伟')) {
                    option.click();
                    return true;
                }
            }
            return false;
        }''')
        print("选择跟单员：吴伟")
        
        # 11. 选择业务员：吴伟
        print("选择业务员...")
        salesman = page.locator("//input[@placeholder='请选择业务员'][1]")
        salesman.wait_for(state="visible", timeout=2000)
        salesman.click(timeout=1000)
        page.wait_for_timeout(1000)
        # 使用JavaScript选择吴伟
        page.evaluate('''() => {
            const options = document.querySelectorAll('.el-select-dropdown__item');
            for (let option of options) {
                if (option.textContent.includes('吴伟')) {
                    option.click();
                    return true;
                }
            }
            return false;
        }''')
        print("选择业务员：吴伟")
        
        # 定位详细地址搜索框旁边的位置图标
        print("定位详细地址搜索框旁边的位置图标...")
        location_icon = page.locator("//input[@placeholder='请输入地址进行搜索']//following::i[@class='el-input__icon dj-common-location-n']")
        # location_icon.wait_for(state="visible", timeout=1000)
        location_icon.click(timeout=1000)
        print("点击位置图标成功！")
        
        # 等待地址输入对话框出现
        # page.wait_for_timeout(1000)
        
        # 定位客户地址输入框并输入内容
        print("定位客户地址输入框...")
        address_input = page.locator("//div[@class='el-dialog__wrapper']//following::input[@placeholder='请输入详细地址']")
        # address_input.wait_for(state="visible", timeout=1000)
        address_input.fill("中国纸包装数字化研发中心")
        print("输入详细地址：中国纸包装数字化研发中心")
        
        #     # 等待选项出现 - 增加等待时间
        # page.wait_for_timeout(3000)
            
            # 定位第一个选项并点击
        print("定位第一个地址选项...")
        first_option = page.locator("//div[@id='amap-sug0']")
        # first_option.wait_for(state="visible", timeout=1000)
        first_option.click(timeout=1000)
        print("选择第一个地址选项成功！")
            
            # 定位标记为"1"的地址（东经科技总部）
        print("定位标记为1的地址...")
            # 使用更灵活的定位方式
        marker_1 = page.locator("//div[contains(@class, 'amap_lib_placeSearch_poi')]").first
        # marker_1.wait_for(state="attached", timeout=1000)
        marker_1.click(timeout=1000)
        print("点击标记为1的地址成功！")
            
            # 等待操作完成
        page.wait_for_timeout(1000)
            
            # 点击选择客户地址的确认按钮 - 使用用户提供的精确定位器
        print("定位并点击选择客户地址的确认按钮...")
            # 用户提供的选择客户地址确认按钮定位器
        address_confirm = page.locator("//label[contains(text(),'经纬度数')]//following::span[contains(text(),'确 认')]")
        # address_confirm.wait_for(state="visible", timeout=1000)
        address_confirm.click(timeout=1000)
        print("点击选择客户地址的确认按钮成功！")
            
            # 等待地址弹窗消失
        print("等待地址弹窗消失...")
        page.wait_for_timeout(1000)
            
        #     # 在新增客户弹窗中点击确认按钮 - 使用用户提供的精确定位器
        # print("定位并点击新增客户弹窗的确认按钮...")
        #     # 用户提供的新增客户确认按钮定位器
        # add_customer_confirm = page.locator("//label[contains(text(),'用户类型')]//following::span[contains(text(),'确 认')]")
        # add_customer_confirm.click(timeout=1000)
        # print("点击新增客户确认按钮成功！")
            
        #     # 等待新增客户操作完成
        # page.wait_for_load_state("networkidle")
        # page.wait_for_timeout(2000)
        # print("新增客户操作完成！")
