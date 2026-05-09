class AdminCheck:
    def __init__(self, page):
        self.page = page
        self.UserName = "//div[@class='oxd-input-group oxd-input-field-bottom-space']//div//input[@class='oxd-input oxd-input--active']"
        self.UserRole = "//label[normalize-space()='User Role']/following::div[contains(@class,'oxd-select-text')][1]"  
        self.EmployeeName = "//input[@placeholder='Type for hints...']"
        self.Status = "//label[normalize-space()='Status']/following::div[contains(@class,'oxd-select-text oxd-select-text')]"        
    def EnterUserName(self, username):
        self.page.wait_for_selector(self.UserName)
        self.page.fill(self.UserName, username)
        
    def SelectUserRole(self, select_Option):
        self.page.wait_for_selector(self.UserRole)
        self.page.click(self.UserRole)
        self.page.get_by_role("option", name=select_Option).click()
        
    def Select_status(self, status):
        self.page.wait_for_selector(self.Status)
        self.page.click(self.Status)
        self.page.get_by_role("option", name=status).click()