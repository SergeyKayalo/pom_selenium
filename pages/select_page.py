from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

from pages.BasePage import BasePage


class SelectPage(BasePage):
    _SELECT_FIELD = (By.ID, 'id_choose_language')
    _RESULT_TEXT = (By.ID, 'result-text')
    _CLICK_BTN = (By.ID, 'submit-id-submit')

    def click_submit(self):
        self.click(self._CLICK_BTN)

    def select_by_text(self, text: str):
        Select(self.find(self._SELECT_FIELD)).select_by_visible_text(text)

    # the browser blocks submit itself (select is required), so there is no
    # JS alert to switch to — only the native validity state to read
    def is_field_valid(self) -> bool:
        return self.driver.execute_script(
            "return arguments[0].checkValidity()",
            self.driver.find_element(*self._SELECT_FIELD),
        )

    def get_validation_message(self) -> str:
        return self.driver.execute_script(
            "return arguments[0].validationMessage",
            self.driver.find_element(*self._SELECT_FIELD),
        )

    def get_result_text(self):
        return self.find(self._RESULT_TEXT).text
