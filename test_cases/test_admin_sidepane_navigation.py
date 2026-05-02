from pages.admin.admin_sidepane_navigation import SidePaneNavigation
from pages.admin.admin_login import AdminLoginPage
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
import time

class TestTwoAdminPage:

    url = "https://bbc.smartitsolutionnepal.com/login"
    username = "admin"
    password = "admin123"

    def test_sidepane_navigation(self, setup):
        self.driver = setup
        self.driver.get(self.url)
        self.driver.maximize_window()

        login_page = AdminLoginPage(self.driver)
        login_page.enter_username(self.username)
        login_page.enter_password(self.password)
        login_page.click_login()
        
        WebDriverWait(self.driver, 10).until(EC.url_contains("dashboard"))
        time.sleep(1)

        sidepane = SidePaneNavigation(self.driver)

        sidepane.navigate_to_create_user()
        assert "create-user" in self.driver.current_url, "Sorry, Navigation to Create User Failed!!"
        time.sleep(1)

        sidepane.navigate_to_manage_user()
        assert "manage-users" in self.driver.current_url, "Sorry, Navigation to Manage Users Failed!!"
        time.sleep(1)

        sidepane.navigate_to_student_database()
        assert "student-database" in self.driver.current_url, "Sorry, Navigation to Student Database Failed!!"
        time.sleep(1)

        sidepane.navigate_to_manage_courses()
        assert "manage-courses" in self.driver.current_url, "Sorry, Navigation to Manage Courses Failed!!"
        time.sleep(1)

        sidepane.navigate_to_upload_worksheet()
        assert "upload-worksheet" in self.driver.current_url, "Sorry, Navigation to Upload Worksheet Failed!!"
        time.sleep(1)

        sidepane.navigate_to_view_activity()
        assert "view-activity" in self.driver.current_url, "Sorry, Navigation to View Activity Failed!!"
        time.sleep(1)

        sidepane.navigate_to_homework_report()
        assert "homework-report" in self.driver.current_url, "Sorry, Navigation to Homework Report Failed!!"
        time.sleep(1)

        sidepane.navigate_to_student_progress()
        assert "student-progress" in self.driver.current_url, "Sorry, Navigation to Student Progress Failed!!"
        time.sleep(1)