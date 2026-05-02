from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

class DeleteUser:
    checkbox_one_xpath = "//tbody/tr[1]/td[1]/input[1]"
    click_mentor_xpath = "//div[@class='_tabs_1gi46_46']//button[2]"
    button_xpath = "//button[normalize-space()='Delete Selected (1)']"
    confirm_delete_xpath = "//button[normalize-space()='Delete']"
    first_row_username_xpath = "//tbody/tr[1]/td[2]"

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 10)

    def click_mentor(self):
        self.wait.until(EC.element_to_be_clickable((By.XPATH, self.click_mentor_xpath))).click()

    def click_checkbox_one(self):
        checkbox = self.wait.until(EC.element_to_be_clickable((By.XPATH, self.checkbox_one_xpath)))
        checkbox.click()

    def click_delete_button(self):
        delete_button = self.wait.until(EC.element_to_be_clickable((By.XPATH, self.button_xpath)))
        delete_button.click()

    def click_confirm_delete(self):
        confirm_delete = self.wait.until(EC.element_to_be_clickable((By.XPATH, self.confirm_delete_xpath)))
        confirm_delete.click()

    def get_first_row_username(self):
        self._username = self.wait.until(EC.presence_of_element_located((By.XPATH, self.first_row_username_xpath))).text
        return self._username

    def is_user_deleted(self):
        return not self.driver.find_elements(By.XPATH, f"//tbody//td[normalize-space()='{self._username}']")
