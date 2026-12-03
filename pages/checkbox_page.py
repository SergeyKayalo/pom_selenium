from selenium.webdriver.common.by import By
from pages.BasePage import BasePage


class CheckboxPage(BasePage):
    _CHECK_BOX = (By.ID, 'id_checkbox_0')
    _CLICK_BTN = (By.ID, 'submit-id-submit')
    _RESULT_TEXT = (By.ID, 'result-text')

    def click_submit(self):
        self.click(self._CLICK_BTN)

    def click_checkbox(self):
        self.click(self._CHECK_BOX)

    def is_checked(self) -> bool:
        return self.driver.find_element(*self._CHECK_BOX).is_selected()

    def get_text_result(self):
        return self.find(self._RESULT_TEXT).text
