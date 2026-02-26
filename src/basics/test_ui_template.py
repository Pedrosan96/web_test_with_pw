import time
from playwright.sync_api import Page, expect


# def test_text_field(page: Page) -> None:
#     page.goto("https://www.saucedemo.com/")
#     # expect(page).to_be_editable
#     page.get_by_role("textbox", name="Username").clear()
#     page.get_by_role("textbox", name="Username").fill("standard_user")

def test_text_from_button(page: Page):
    page.goto("https://www.skyscanner.com.mx/")
    time.sleep(3)
    value = page.get_by_role("button", name="Buscar").inner_text()
    print(value)

def test_check_boxes(page:Page):
    page.goto("https://www.bing.com/account/general?ru")
    expect(page.get_by_role("checkbox", name="Search Suggestions")).to_be_checked()
    page.get_by_role("checkbox", name="Search Suggestions").uncheck()
    time.sleep(2)
    page.get_by_role("checkbox", name="Search Suggestions").check()
