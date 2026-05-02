from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from pages.admin.admin_login import AdminLoginPage
from pages.admin.admin_sidepane_navigation import SidePaneNavigation
from pages.admin.upload_worksheet import UploadWorksheetPage
import time

from pages.mentor import mentor_upload_activity
from pages.mentor.mentor_login import MentorLoginPage
from pages.mentor.mentor_upload_activity import MentorUploadActivityPage

url = "https://bbc.smartitsolutionnepal.com/login"
username = "mentor1"
password = "admin123"

def test_upload_worksheet(setup):
    driver = setup
    driver.get(url)
    driver.maximize_window()

    login_page = MentorLoginPage(driver)
    login_page.enter_username(username)
    login_page.enter_password(password)
    login_page.click_login()
    time.sleep(1)

    WebDriverWait(driver, 10).until(EC.url_contains("dashboard"))
    assert "dashboard" in driver.current_url, "Login failed"

    mentor_upload = MentorUploadActivityPage(driver)
    mentor_upload.click_upload_activity()
    time.sleep(1)

    mentor_upload.enter_title("This is title")
    time.sleep(1)
    mentor_upload.enter_description("This is description")
    time.sleep(1)

    mentor_upload.click_checkbox_one()
    time.sleep(1)
    mentor_upload.click_checkbox_two()
    time.sleep(1)

    driver.execute_script("window.scrollBy(0, 500);")
    time.sleep(1)

    mentor_upload.select_files(r"C:\Users\Swift Go\Pictures\Screenshots\Screenshot 2026-01-04 125915.png")
    time.sleep(1)

    # file_input = driver.find_element(By.XPATH, "//input[@type='file']")
    # number_of_files_selected = driver.execute_script("return arguments[0].files.length", file_input)
    # assert number_of_files_selected > 0, "File was not selected. Check the file path."

    mentor_upload.click_upload_button()
    time.sleep(2)

    success = WebDriverWait(driver, 10).until(
    EC.presence_of_element_located((By.XPATH, "//*[contains(text(),'successfully')]")))

    print(success.text)

    assert success.is_displayed()
            


