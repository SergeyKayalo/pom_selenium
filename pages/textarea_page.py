from selenium.webdriver.common.by import By
from pages.BasePage import BasePage


class TextareaPage(BasePage):
    _CLICK_BTN = (By.ID, 'submit-id-submit')
    _RESULT_TEXT = (By.ID, 'result-text')
    _TEXT_AREA = (By.ID, 'id_text_area')

    def click_submit(self):
        self.click(self._CLICK_BTN)

    def fill_text(self, text: str):
        self.find(self._TEXT_AREA).send_keys(text)

    def get_result_text(self):
        return self.find(self._RESULT_TEXT).text
