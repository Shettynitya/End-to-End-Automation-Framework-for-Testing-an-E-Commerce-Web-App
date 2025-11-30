from selenium.webdriver.common.by import By

class HomePage:
    def __init__(self, driver):
        self.driver = driver
        self.products_title = (By.CLASS_NAME, "title")

    def get_title(self):
        return self.driver.find_element(*self.products_title).text
