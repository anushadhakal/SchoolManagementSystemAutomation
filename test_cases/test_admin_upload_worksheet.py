from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from pages.admin.admin_login import AdminLoginPage
from pages.admin.admin_sidepane_navigation import SidePaneNavigation
from pages.admin.upload_worksheet import UploadWorksheetPage
import time

url = "https://bbc.smartitsolutionnepal.com/login"
username = "admin"
password = "admin123"

def test_upload_worksheet(setup):
    driver = setup
    driver.get(url)
    driver.maximize_window()

    login_page = AdminLoginPage(driver)
    login_page.enter_username(username)
    login_page.enter_password(password)
    login_page.click_login()
    time.sleep(1)

    WebDriverWait(driver, 10).until(EC.url_contains("dashboard"))
    assert "dashboard" in driver.current_url, "Login failed"

    nav = SidePaneNavigation(driver)
    nav.navigate_to_upload_worksheet()
    time.sleep(1)

    upload = UploadWorksheetPage(driver)
    upload.click_upload_button()
    time.sleep(1)
    upload.enter_title("worksheet1")
    time.sleep(1)
    upload.select_target_audience("All Franchises")
    time.sleep(1)
    upload.enter_description("This is a description for worksheet 1.")
    time.sleep(1)
    upload.choose_file(r"C:\Users\Swift Go\Pictures\Screenshots\Screenshot 2026-02-10 164105.png")
    time.sleep(1)

    # Check that the file was actually attached to the input before clicking upload
    # files.length tells us how many files are selected — it should be 1
    file_input = driver.find_element(By.XPATH, "//input[@type='file']")
    number_of_files_selected = driver.execute_script("return arguments[0].files.length", file_input)
    assert number_of_files_selected > 0, "File was not selected. Check the file path."

    upload.click_final_upload_button()

    # After uploading, wait for a success message to appear on the screen
    # We look for any element that contains the word "success" or "Success"
    success_message = WebDriverWait(driver, 15).until(
        EC.visibility_of_element_located((By.XPATH, "//*[contains(text(),'success') or contains(text(),'Success')]"))
    )
    assert success_message.is_displayed(), "Upload did not succeed. No success message was shown."

