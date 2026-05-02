import time
from pages.admin.admin_login import AdminLoginPage
from pages.admin.admin_sidepane_navigation import SidePaneNavigation
from pages.admin.student_database import StudentDatabasePage
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class TestStudentDatabase:
    url = "https://bbc.smartitsolutionnepal.com/login"
    username = "admin"
    password = "admin123"
    target_student_id = "anmol.khanal.bbc1"

    def test_verify_student_search(self, setup):
        self.driver = setup
        self.driver.get(self.url)
        self.driver.maximize_window()

        login_page = AdminLoginPage(self.driver)
        login_page.enter_username(self.username)
        login_page.enter_password(self.password)
        login_page.click_login()

        WebDriverWait(self.driver, 10).until(EC.url_contains("dashboard"))

        nav = SidePaneNavigation(self.driver)
        nav.navigate_to_student_database()
        
        assert "student-database" in self.driver.current_url, "Failed to reach Student Database!"

        student_db = StudentDatabasePage(self.driver)
        student_db.search_for_student(self.target_student_id)
        time.sleep(2)

        actual_id = student_db.get_visible_student_id()
        
        print(f"\nSearching for: {self.target_student_id}")
        print(f"Result found: {actual_id}")

        assert actual_id == self.target_student_id, f"Search failure! Expected {self.target_student_id} but found {actual_id}"

        time.sleep(2)