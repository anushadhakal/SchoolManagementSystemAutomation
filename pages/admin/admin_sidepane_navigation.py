from selenium.webdriver.common.by import By 
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

class SidePaneNavigation:
    create_user_xpath = "//span[normalize-space()='Create User']"
    manage_user_xpath = "//span[normalize-space()='Manage Users']"
    student_database_xpath = "//span[normalize-space()='Student Database']"
    manage_courses_xpath = "//span[normalize-space()='Manage Courses']"
    upload_worksheet_xpath = "//span[normalize-space()='Upload Worksheet']"
    view_Activity_xpath = "//span[normalize-space()='View Activity']"
    homework_report_xpath = "//span[normalize-space()='Homework Report']"
    student_progress_xpath = "//span[normalize-space()='Student Progress']"

    def __init__(self, driver):
        self.driver = driver 

    def navigate_to_create_user(self):
        WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located((By.XPATH, self.create_user_xpath))).click()

    def navigate_to_manage_user(self):
        WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located((By.XPATH, self.manage_user_xpath))).click()

    def navigate_to_student_database(self):
        WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located((By.XPATH, self.student_database_xpath))).click()

    def navigate_to_manage_courses(self):
        WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located((By.XPATH, self.manage_courses_xpath))).click()

    def navigate_to_upload_worksheet(self):
        WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located((By.XPATH, self.upload_worksheet_xpath))  ).click()

    def navigate_to_view_activity(self):
        WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located((By.XPATH, self.view_Activity_xpath))).click()

    def navigate_to_homework_report(self):
        WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located((By.XPATH, self.homework_report_xpath))).click()

    def navigate_to_student_progress(self):
        WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located((By.XPATH, self.student_progress_xpath))).click()


