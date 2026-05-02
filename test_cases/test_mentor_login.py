from pages.mentor.mentor_login import MentorLoginPage
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
import time

class TestMentorLogin:

    url = "https://bbc.smartitsolutionnepal.com/login"
    username = "mentor1"
    password = "admin123"
    invalid_username = "invalid_user"
    empty_username = ""
    empty_password = ""

    def test_valid_login(self, setup):
        self.driver = setup
        self.driver.get(self.url)

        login_page = MentorLoginPage(self.driver)
        login_page.enter_username(self.username)
        login_page.enter_password(self.password)
        login_page.click_login()
        time.sleep(2)

        WebDriverWait(self.driver, 10).until(EC.url_contains("dashboard"))

        assert "dashboard" in self.driver.current_url, "Sorry, Login Failed!!"

  
    def test_invalid_login(self, setup):
        self.driver = setup
        self.driver.get(self.url)
        self.driver.maximize_window()

        login_page = MentorLoginPage(self.driver)
        login_page.enter_username(self.invalid_username)
        login_page.enter_password(self.password)
        login_page.click_login()
        time.sleep(1)

        assert "dashboard" not in self.driver.current_url, "Sorry, You were able to login with invalid username!!"
        

    def test_empty_fields(self, setup):
        self.driver = setup
        self.driver.get(self.url)
        self.driver.maximize_window()

        login_page = MentorLoginPage(self.driver)
        login_page.enter_username(self.empty_username)
        login_page.enter_password(self.empty_password)
        login_page.click_login()
        time.sleep(1)

        assert "login" in self.driver.current_url, "Sorry, You were able to login with empty fields!!"
