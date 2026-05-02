from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

class ManageUsersPage:
    parents_button_xpath = "//button[4]"
    mentors_button_xpath = "//div[@class='_tabs_1gi46_46']//button[2]"
    checkbox_one_xpath = "//tbody/tr[1]/td[1]/input"
    checkbox_three_xpath = "//tbody/tr[3]/td[1]/input"
    checkbox_five_xpath = "//tbody/tr[5]/td[1]/input"
    all_checkbox_path = "//input[@type='checkbox']"

    def __init__(self, driver):
        self.driver = driver

    def click_parents_button(self):
        WebDriverWait(self.driver, 10).until(EC.element_to_be_clickable((By.XPATH, self.parents_button_xpath))).click()

    def click_checkbox_one(self):
        WebDriverWait(self.driver, 10).until(EC.element_to_be_clickable((By.XPATH, self.checkbox_one_xpath))).click()

    def click_checkbox_three(self):
        WebDriverWait(self.driver, 10).until(EC.element_to_be_clickable((By.XPATH, self.checkbox_three_xpath))).click()

    def click_checkbox_five(self):
        WebDriverWait(self.driver, 10).until(EC.element_to_be_clickable((By.XPATH, self.checkbox_five_xpath))).click()

    def click_mentors_button(self):
        WebDriverWait(self.driver, 10).until(EC.element_to_be_clickable((By.XPATH, self.mentors_button_xpath))).click()
     
    def click_all_checkboxes(self):
        checkboxes = WebDriverWait(self.driver, 10).until(EC.presence_of_all_elements_located((By.XPATH, self.all_checkbox_path)))
        for checkbox in checkboxes:
            if not checkbox.is_selected():
                checkbox.click()

    def counting_checkboxes(self):
        checkboxes = WebDriverWait(self.driver, 10).until(EC.presence_of_all_elements_located((By.XPATH, self.all_checkbox_path)))
        return len(checkboxes)

    def count_selected_checkboxes(self):
        checkboxes = self.driver.find_elements(By.XPATH, self.all_checkbox_path)
        return sum(1 for cb in checkboxes if cb.is_selected())


