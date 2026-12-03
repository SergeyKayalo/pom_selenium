from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

from pages.BasePage import BasePage


class InputPage(BasePage):
    _INPUT_FIELD = (By.ID, 'id_text_string')
    _RESULT_TEXT = (By.ID, 'result-text')
    _ERROR_TEXT = (By.ID, 'error_1_id_text_string')

    def enter_text(self, text: str):
        self.find(self._INPUT_FIELD).send_keys(text, Keys.ENTER)

    def get_result_text(self):
        return self.find(self._RESULT_TEXT).text

    def get_error_text(self):
        return self.find(self._ERROR_TEXT).text