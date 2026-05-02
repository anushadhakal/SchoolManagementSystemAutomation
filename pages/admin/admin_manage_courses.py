from selenium.webdriver.common.by import By

class ManageCoursesPage:
    add_course_xpath = "//button[normalize-space()='Add Course']"
    class_field_xpath = "//input[@id='class']"
    coursename_field_xpath = "//input[@id='courseName']"
    description_field_xpath = "//textarea[@placeholder='Enter course description']"
    create_button_xpath = "//button[@type='submit']"
    delete_button_xpath = "//tbody/tr[1]/td[4]/div[1]/button[2]"
    rows_count = "//tbody/tr"

    def __init__(self, driver):
        self.driver = driver 

    def click_add_course(self):
        self.driver.find_element(By.XPATH, self.add_course_xpath).click()

    def enter_class_name(self, classname):
        self.driver.find_element(By.XPATH, self.class_field_xpath).send_keys(classname)

    def enter_course_name(self, coursename):
        self.driver.find_element(By.XPATH, self.coursename_field_xpath).send_keys(coursename)

    def enter_description(self, description):
        self.driver.find_element(By.XPATH, self.description_field_xpath).send_keys(description)

    def click_create_button(self):
        self.driver.find_element(By.XPATH, self.create_button_xpath).click()

    def click_delete_button(self):
        self.driver.find_element(By.XPATH, self.delete_button_xpath).click()

    def get_row_count(self):
        rows = self.driver.find_elements(By.XPATH, self.rows_count)
        return len(rows)
        