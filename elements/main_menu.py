from selenium.webdriver.common.by import By
from pages.BasePage import BasePage


class MainMenu(BasePage):
    URL = "https://www.qa-practice.com/"

    # the 5 visible buttons in "Try testing these simple elements" on the homepage
    LINKS = {
        "inputs": "Text input",
        "buttons": "Simple button",
        "checkbox": "Single checkbox",
        "textarea": "Text area",
        "select": "Select input",
    }

    def go_to(self, name: str):
        self.open()
        # scoped to #content: the same texts also exist in the hidden left menu
        self.click((By.XPATH, f"//div[@id='content']//a[normalize-space()='{self.LINKS[name]}']"))
