from pages.login_page import LoginPage
from utils.config_reader import load_config
from utils.data_loader import load_test_data
import time

def test_login(page):
    config = load_config()
    data = load_test_data()
    
    page.goto(config["base_url"])
    login = LoginPage(page)
    
    #Invalid login attempt
    login.login(data["Invalid_login"]["username"], data["Invalid_login"]["password"])
    
    error_text = login.get_error_message()
    print("Error message displayed:", error_text)
    
    assert error_text == "Invalid credentials" 
    
    #Valid login attempt
    Valid = login.login(data["login"]["username"], data["login"]["password"])
    if Valid != error_text:
        print("Login successful with valid credentials.")
    else:
        print("Login failed with valid credentials.")
    time.sleep(3)