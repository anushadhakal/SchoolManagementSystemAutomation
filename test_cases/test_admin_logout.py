from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from pages.admin.admin_login import AdminLoginPage
from pages.admin.admin_logout import AdminLogoutPage
from pages.admin.admin_manage_courses import ManageCoursesPage
from pages.admin.admin_manage_users import ManageUsersPage
from pages.admin.admin_sidepane_navigation import SidePaneNavigation
import time

from pages.admin.upload_worksheet import UploadWorksheetPage


url = "https://bbc.smartitsolutionnepal.com/login"
username = "admin"
password = "admin123"
def test_create_user(setup):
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

    logout = AdminLogoutPage(driver)
    logout.click_logout_buttton()

    assert "login" in driver.current_url, "Sorry, Logout Failed!!"
