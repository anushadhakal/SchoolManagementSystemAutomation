from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class UploadWorksheetPage:
    upload_button_xpath = "//div[@class='_header_oyzgv_24']//button[@type='button']"
    title_field_xpath = "//input[@id='title']"
    target_audience_xpath = "//select[@name='targetType']"
    description_field_xpath = "//textarea[@placeholder='Enter description']"
    choose_file_xpath = "//input[@type='file']"
    final_upload_button_xpath = "//button[@type='submit']"

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 10)

    def click_upload_button(self):
        self.wait.until(EC.element_to_be_clickable((By.XPATH, self.upload_button_xpath))).click()

    def enter_title(self, title):
        self.wait.until(EC.visibility_of_element_located((By.XPATH, self.title_field_xpath))).send_keys(title) 

    def select_target_audience(self, audience):
        element = self.wait.until(EC.presence_of_element_located((By.XPATH, self.target_audience_xpath)))
        select_element = Select(element)
        select_element.select_by_visible_text(audience)

    def enter_description(self, description):
        self.wait.until(EC.visibility_of_element_located((By.XPATH, self.description_field_xpath))).send_keys(description)

    def choose_file(self, file_path):
        file_input = self.wait.until(EC.presence_of_element_located((By.XPATH, self.choose_file_xpath)))
        self.driver.execute_script("arguments[0].style.display='block';", file_input)
        file_input.send_keys(file_path)
        self.driver.execute_script("arguments[0].dispatchEvent(new Event('change', {bubbles:true}));", file_input)

    def click_final_upload_button(self):
        self.wait.until(EC.element_to_be_clickable((By.XPATH, self.final_upload_button_xpath))).click()

