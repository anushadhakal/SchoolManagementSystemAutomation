from pages.admin.admin_login import AdminLoginPage
from pages.admin.admin_create_user import AdminCreateUser
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from pages.admin.admin_sidepane_navigation import SidePaneNavigation
import time

from pages.admin.delete_user import DeleteUser

class TestThreeAdminPage:
    url = "https://bbc.smartitsolutionnepal.com/login"
    username = "admin"
    password = "admin123"

    def test_create_user(self, setup):
        self.driver = setup
        self.driver.get(self.url)
        self.driver.maximize_window()

        login_page = AdminLoginPage(self.driver)
        login_page.enter_username(self.username)
        login_page.enter_password(self.password)
        login_page.click_login()

        WebDriverWait(self.driver, 10).until(EC.url_contains("dashboard"))
        assert "dashboard" in self.driver.current_url, "Sorry, Login Failed!!"

        slide_pane = SidePaneNavigation(self.driver)
        slide_pane.navigate_to_create_user()
        assert "create-user" in self.driver.current_url, "Sorry, Navigation to Create User Failed!!"
        time.sleep(2)

        slide_pane.navigate_to_manage_user()
        time.sleep(2)

        navigate_mentor = DeleteUser(self.driver)
        navigate_mentor.click_mentor()
        time.sleep(1)


        create_page = AdminCreateUser(self.driver)
        rows_before = create_page.get_row_count()

        slide_pane.navigate_to_create_user()
        time.sleep(2)


        create_page.enter_userid("123456780911")
        create_page.enter_password("anusha")
        create_page.select_role("Mentor")
        create_page.enter_phone_number("9800000000")
        create_page.enter_assigned_franchise("bbc1")
        self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight); ")
        # create_page.enter_assigned_mentor("anusha")
        create_page.click_create_user_button()
        time.sleep(2)

        create_page.click_cross_button()
        time.sleep(2)

        slide_pane.navigate_to_manage_user()
        time.sleep(2)

        navigate_mentor = DeleteUser(self.driver)
        navigate_mentor.click_mentor()
        time.sleep(1)

        rows_after = create_page.get_row_count()
        assert rows_after == rows_before + 1, "user creation failed"
        print("user created successfully")




