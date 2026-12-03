from elements.main_menu import MainMenu
from pages.button_page import ButtonPage
from pages.input_page import InputPage
from pages.checkbox_page import CheckboxPage
from pages.textarea_page import TextareaPage
from pages.select_page import SelectPage

# input
def test_input_text(driver):
    MainMenu(driver).go_to("inputs")
    input_page = InputPage(driver)
    input_page.enter_text("hello_test")
    assert input_page.get_result_text() == "hello_test"

def test_input_text_negative(driver):
    MainMenu(driver).go_to("inputs")
    input_page = InputPage(driver)
    input_page.enter_text("Привет, мир!")
    assert input_page.get_error_text() == "Enter a valid string consisting of letters, numbers, underscores or hyphens."

# button
def test_button_page(driver):
    MainMenu(driver).go_to("buttons")
    button_page = ButtonPage(driver)
    button_page.click_submit()
    assert button_page.get_result_text() == "Submitted"

# checkbox
def test_checkbox_page(driver):
    MainMenu(driver).go_to("checkbox")
    checkbox_page = CheckboxPage(driver)
    checkbox_page.click_checkbox()
    assert checkbox_page.is_checked()
    checkbox_page.click_submit()
    assert checkbox_page.get_text_result() == "select me or not"

# textarea
def test_textarea_page(driver):
    MainMenu(driver).go_to("textarea")
    textarea_page = TextareaPage(driver)
    textarea_page.fill_text("hello_test")
    textarea_page.click_submit()
    assert textarea_page.get_result_text() == "hello_test"

# select
def test_select_page(driver):
    MainMenu(driver).go_to("select")
    select_page = SelectPage(driver)
    select_page.select_by_text("JavaScript")
    assert select_page.is_field_valid()
    select_page.click_submit()
    assert select_page.get_result_text() == "JavaScript"

def test_select_page_negative(driver):
    MainMenu(driver).go_to("select")
    select_page = SelectPage(driver)
    assert not select_page.is_field_valid()
    select_page.click_submit()
    assert select_page.get_validation_message()