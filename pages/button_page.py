from selenium.webdriver.common.by import By
from pages.BasePage import BasePage


class ButtonPage(BasePage):
    _CLICK_BTN = (By.ID, 'submit-id-submit')
    _RESULT_TEXT = (By.ID, 'result-text')

    def click_submit(self):
        self.click(self._CLICK_BTN)

    def get_result_text(self):
        return self.find(self._RESULT_TEXT).text
