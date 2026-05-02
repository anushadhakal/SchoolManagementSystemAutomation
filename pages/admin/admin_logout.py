from selenium.webdriver.common.by import By

class AdminLogoutPage:
    logout_button_xpath = "//button[@title='Logout']"

    def __init__(self, driver):
        self.driver = driver 

    def click_logout_buttton(self):
        self.driver.find_element(By.XPATH, self.logout_button_xpath).click()