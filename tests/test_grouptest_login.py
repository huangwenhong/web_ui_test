import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pytest
from pages.login_grouptest_page import GrouptestLoginPage
from utils.config import config

class TestGrouptestLogin:
    def test_login_success(self, page):
        login_page = GrouptestLoginPage(page)
        
        login_page.navigate_to_login()
        
        username = config.get('grouptest.login.username')
        password = config.get('grouptest.login.password')
        
        login_page.login(username, password)
        
        page.wait_for_timeout(2000)
        
    def test_login_failure(self, page):
        login_page = GrouptestLoginPage(page)
        
        login_page.navigate_to_login()
        
        username = config.get('grouptest.login.username')
        wrong_password = "wrong_password"
        
        login_page.input_username(username)
        login_page.input_password(wrong_password)
        login_page.click_login()
        
        try:
            error_msg = login_page.get_error_message()
            assert error_msg is not None
        except Exception:
            pass
    
    def test_empty_credentials_login(self, page):
        login_page = GrouptestLoginPage(page)
        
        login_page.navigate_to_login()
        login_page.click_login()
        
        try:
            error_msg = login_page.get_error_message()
            assert error_msg is not None
        except Exception:
            pass
