from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from pages.admin.admin_login import AdminLoginPage
from pages.admin.admin_sidepane_navigation import SidePaneNavigation
from pages.admin.delete_user import DeleteUser
import time

url = "https://bbc.smartitsolutionnepal.com/login"
username = "admin"
passssword = "admin123"

def test_delete_user(setup):
    driver = setup
    driver.get(url)
    driver.maximize_window()

    login_page = AdminLoginPage(driver)
    login_page.enter_username(username)
    login_page.enter_password(passssword)
    login_page.click_login()
    time.sleep(1)

    WebDriverWait(driver, 10).until(EC.url_contains("dashboard"))
    assert "dashboard" in driver.current_url, "Sorry, Login Failed!!"

    sidepane = SidePaneNavigation(driver)
    sidepane.navigate_to_manage_user()

    delete = DeleteUser(driver)
    delete.click_mentor()
    time.sleep(1)


    delete.click_checkbox_one()
    time.sleep(1)
    delete.click_delete_button()
    time.sleep(1)
    delete.click_confirm_delete()
    time.sleep(2)

    delete.get_first_row_username()
    
    assert delete.is_user_deleted(), "unable to delete"
    print("mentor deleted successfully")