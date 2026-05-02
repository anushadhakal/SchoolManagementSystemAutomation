from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from pages.admin.admin_login import AdminLoginPage
from pages.admin.admin_manage_courses import ManageCoursesPage
from pages.admin.admin_manage_users import ManageUsersPage
from pages.admin.admin_sidepane_navigation import SidePaneNavigation
import time


url = "https://bbc.smartitsolutionnepal.com/login"
username = "admin"
password = "admin123"

def test_create_course(setup):
    driver = setup
    driver.get(url)
    driver.maximize_window()

    login_page = AdminLoginPage(driver)
    login_page.enter_username(username)
    login_page.enter_password(password)
    login_page.click_login()
    time.sleep(1)

    WebDriverWait(driver, 10).until(EC.url_contains("dashboard"))

    assert "dashboard" in driver.current_url, "Sorry, Login Failed!!"

    nav = SidePaneNavigation(driver)
    nav.navigate_to_manage_courses()
    time.sleep(1)

    manage_courses = ManageCoursesPage(driver)

    row_count_before = manage_courses.get_row_count()

    manage_courses.click_add_course()
    time.sleep(1)
    manage_courses.enter_class_name("class 1")
    time.sleep(1)
    manage_courses.enter_course_name("course 1")
    time.sleep(1)
    manage_courses.enter_description("This is a description for course 1.")
    time.sleep(1)
    manage_courses.click_create_button()
    time.sleep(2)

    row_count_after = manage_courses.get_row_count()

    assert row_count_after == row_count_before + 1, "Course creation failed!!"
    print("Course created successfully!!")