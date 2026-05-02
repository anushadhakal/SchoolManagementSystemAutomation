from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from pages.admin.admin_login import AdminLoginPage
from pages.admin.admin_manage_users import ManageUsersPage
from pages.admin.admin_sidepane_navigation import SidePaneNavigation
import time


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

    nav = SidePaneNavigation(driver)
    nav.navigate_to_manage_user()
    time.sleep(1)

    checkbox = ManageUsersPage(driver)
    checkbox.click_parents_button()
    time.sleep(1)
    checkbox.click_checkbox_one()
    time.sleep(1)

    checkbox.click_checkbox_three()
    time.sleep(1)

    checkbox.click_checkbox_five()
    time.sleep(1)

    selected = checkbox.count_selected_checkboxes()
    assert selected == 3, f"Expected 3 checkboxes selected, but found {selected}"
    print("3 checkboxes are selected")

    checkbox.click_mentors_button()
    time.sleep(1)

    checkbox.click_all_checkboxes()
    time.sleep(2)

    total_checkboxes = checkbox.counting_checkboxes()

    # if total_checkboxes == 6:
    #     print("All the checkboxes are checked successfully!")

    assert total_checkboxes == 12, f"Expected 6 boxes, but only found {total_checkboxes}"
    print("All the checkboxes are checked successfully!")








