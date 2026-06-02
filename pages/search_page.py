class SearchPage:
    def __init__(self,page):
        self.page = page
        self.search_panel = "//input[@placeholder='Search']"
        self.admin_click = "//span[normalize-space()='Admin']"
        self.user_search = "//button[@type='submit']"
        
    def search(self,srh):
        self.page.fill(self.search_panel, srh)
        self.page.click(self.admin_click)
        self.page.click(self.user_search)
        
    def verify_search_element(self):
        self.page.wait_for_selector(self.search_panel)
        search_element = self.page.locator(self.search_panel)
        
        if search_element.is_visible():
            print("Search element is visible.")
            return True
        else:
            print("Search element is not visible.")
            return False