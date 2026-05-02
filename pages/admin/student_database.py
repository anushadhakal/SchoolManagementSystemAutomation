from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

class StudentDatabasePage:
    search_input_xpath = "//input[@placeholder='Search by Student ID...']"
    
    # This finds the Student ID text in the first row of the table
    first_row_id_xpath = "//table/tbody/tr[1]/td[1]"

    def __init__(self, driver):
        self.driver = driver

    def search_for_student(self, student_id):
        search_field = WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located((By.XPATH, self.search_input_xpath)))
        search_field.clear()
        search_field.send_keys(student_id)

    def get_visible_student_id(self):
        """Reads the ID of the first person visible in the table"""
        element = WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located((By.XPATH, self.first_row_id_xpath)))
        return element.text


