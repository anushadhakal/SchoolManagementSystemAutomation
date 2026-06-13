
from pages.admin.admin_login import AdminLoginPage
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class Test0neAdminPage:

    url = "https://bbc.smartitsolutionnepal.com/login"
    username = "admin"
    password = "admin123"
    invalid_username = "invalid_user"
    empty_username = ""
    empty_password = ""

    def test_valid_login(self, setup):
        self.driver = setup
        self.driver.get(self.url)

        login_page = AdminLoginPage(self.driver)
        login_page.enter_username(self.username)
        login_page.enter_password(self.password)
        login_page.click_login()

        WebDriverWait(self.driver, 10).until(EC.url_contains("dashboard"))

        assert "dashboard" in self.driver.current_url, "Sorry, Login Failed!!"

  
    def test_invalid_login(self, setup):
        self.driver = setup
        self.driver.get(self.url)
        self.driver.maximize_window()

        login_page = AdminLoginPage(self.driver)
        login_page.enter_username(self.invalid_username)
        login_page.enter_password(self.password)
        login_page.click_login()

        assert "dashboard" not in self.driver.current_url, "Sorry, You were able to login with invalid username!!"
        print("you did it correctly")
        

    def test_empty_fields(self, setup):
        self.driver = setup
        self.driver.get(self.url)
        self.driver.maximize_window()

        login_page = AdminLoginPage(self.driver)
        login_page.enter_username(self.empty_username)
        login_page.enter_password(self.empty_password)
        login_page.click_login()

        assert "login" in self.driver.current_url, "Sorry, You were able to login with empty fields!!"



# How this code looks if it was not inside the class ??

# from pages.admin.admin_login import AdminLoginPage
# from selenium.webdriver.support import expected_conditions as EC
# from selenium.webdriver.support.ui import WebDriverWait

# # Global Variables (instead of Class variables)
# URL = "https://bbc.smartitsolutionnepal.com/login"
# USERNAME = "admin"
# PASSWORD = "admin123"
# INVALID_USERNAME = "invalid_user"
# EMPTY_STR = ""

# def test_valid_login(setup):
#     # No 'self'! We use 'setup' directly as the driver
#     driver = setup
#     driver.get(URL)

#     login_page = AdminLoginPage(driver)
#     login_page.enter_username(USERNAME)
#     login_page.enter_password(PASSWORD)
#     login_page.click_login()

#     WebDriverWait(driver, 10).until(EC.url_contains("dashboard"))
#     assert "dashboard" in driver.current_url, "Sorry, Login Failed!!"

# def test_invalid_login(setup):
#     driver = setup
#     driver.get(URL)
#     driver.maximize_window()

#     login_page = AdminLoginPage(driver)
#     login_page.enter_username(INVALID_USERNAME)
#     login_page.enter_password(PASSWORD)
#     login_page.click_login()

#     assert "dashboard" not in driver.current_url, "Sorry, You were able to login with invalid username!!"

# def test_empty_fields(setup):
#     driver = setup
#     driver.get(URL)
#     driver.maximize_window()

#     login_page = AdminLoginPage(driver)
#     login_page.enter_username(EMPTY_STR)
#     login_page.enter_password(EMPTY_STR)
#     login_page.click_login()

#     assert "login" in driver.current_url, "Sorry, You were able to login with empty fields!!"