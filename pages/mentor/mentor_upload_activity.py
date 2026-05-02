from selenium.webdriver.common.by import By

class MentorUploadActivityPage:
    upload_activity_xpath = "//span[normalize-space()='Upload Activity']"
    title_xpath = "//input[@placeholder='Enter activity title']"
    description_xpath = "//textarea[@placeholder='Enter description']"
    checkbox_one_xpath = "//input[@name='visibleToAdmins']"
    checkbox_two_xpath = "//label[normalize-space()='Franchise Admin']"
    select_files_xpath = "//input[@type='file']"
    upload_button_xpath = "//button[@type='submit']"
    
    def __init__(self, driver):
        self.driver = driver

    def click_upload_activity(self):
        self.driver.find_element(By.XPATH, self.upload_activity_xpath).click()

    def enter_title(self, title):
        self.driver.find_element(By.XPATH, self.title_xpath).send_keys(title)

    def enter_description(self, description):
        self.driver.find_element(By.XPATH, self.description_xpath).send_keys(description)

    def click_checkbox_one(self):
        self.driver.find_element(By.XPATH, self.checkbox_one_xpath).click()

    def click_checkbox_two(self):
        self.driver.find_element(By.XPATH, self.checkbox_two_xpath).click()

    def select_files(self, file_path):
        file_input = self.driver.find_element(By.XPATH, self.select_files_xpath)
        file_input.send_keys(file_path)

    def click_upload_button(self):
        self.driver.find_element(By.XPATH, self.upload_button_xpath).click()