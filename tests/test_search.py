from pages.login_page import LoginPage
from pages.search_page import SearchPage
from pages.admin_check import AdminCheck
from utils.config_reader import load_config
from utils.data_loader import load_test_data
import time

def test_search(page):
    config = load_config()
    data = load_test_data()

    page.goto(config["base_url"])
    
    login = LoginPage(page)
    login.login(data["login"]["username"], data["login"]["password"])
    
    search = SearchPage(page)
    
    assert search.verify_search_element()
    search.search(data["Pannel_search"]["search1"])
    
    admincheck = AdminCheck(page)
    admincheck.EnterUserName(data["System_user"]["username"])
    admincheck.SelectUserRole(data["System_user"]["userrole1"])
    admincheck.SelectUserRole(data["System_user"]["userrole2"])
    admincheck.Select_status(data["System_user"]["Status1"])
    admincheck.Select_status(data["System_user"]["Status2"])
    time.sleep(5)