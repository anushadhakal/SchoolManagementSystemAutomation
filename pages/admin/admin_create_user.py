from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support.ui import Select



class AdminCreateUser:
    userid_id = "userId"
    password_id = "password"
    role_xpath = "//select[@name='role']"
    phone_number_id = "phone"
    assigned_franchise_xpath = "//input[@id='franchiseAdminId']"
    assigned_mentor_id = "assignedMentor"
    create_user_button_xpath = "//button[@type='submit']"
    cross_button_xpath = "//button[normalize-space()='×']"

    rows_xpath = "//tbody/tr"

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 10)

    def enter_userid(self, userid):
        self.wait.until(EC.visibility_of_element_located((By.ID, self.userid_id))).send_keys(userid)

    def enter_password(self, password):
        self.wait.until(EC.visibility_of_element_located((By.ID, self.password_id))).send_keys(password)

    def select_role(self, role):
        element = self.wait.until(EC.visibility_of_element_located((By.XPATH, self.role_xpath)))
        select = Select(element)
        select.select_by_visible_text(role)

    def enter_phone_number(self, phonenumber):
        self.wait.until(EC.visibility_of_element_located((By.ID, self.phone_number_id))).send_keys(phonenumber)

    def enter_assigned_franchise(self, franchise):
        self.wait.until(EC.visibility_of_element_located((By.XPATH, self.assigned_franchise_xpath))).send_keys(franchise)

    def enter_assigned_mentor(self, mentor):
        self.wait.until(EC.visibility_of_element_located((By.ID, self.assigned_mentor_id))).send_keys(mentor)

    def click_create_user_button(self):
        self.wait.until(EC.element_to_be_clickable((By.XPATH, self.create_user_button_xpath))).click()

    def click_cross_button(self):     
        self.wait.until(EC.element_to_be_clickable((By.XPATH, self.cross_button_xpath))).click()

    def get_row_count(self):
        rows = self.driver.find_elements(By.XPATH, self.rows_xpath)
        return len(rows)
