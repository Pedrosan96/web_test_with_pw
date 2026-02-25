import re
import time
from playwright.sync_api import Page, expect

# def test_has_title(page:Page):
#     page.goto("https://playwright.dev/")
#
#     expect(page).to_have_title(re.compile("Playwright"))
#
# def test_get_started_link(page:Page):
#     page.goto("https://playwright.dev/")
#
#     page.get_by_role("link", name="Get started").click()
#
#     expect(page.get_by_role("heading", name="Installation")).to_be_visible()
#
#
# # Id = “searchBox” , #id —> css for that element
# # class= “classname” , .classname —> for that element
# # placeholder= “enter name” , [placeholder=‘value’]
# # .classname[attribute=‘value’]
#
# def test_cssExample(page: Page) -> None:
#     page.goto("https://www.saucedemo.com/")
#     # ID --> how to convert into cssSelector
#     # page.locator("#user-name").fill("srendra")
#     # page.locator("css=input#user-name").fill("srendra")
#     # page.locator(".submit-button btn_action").click()
#     # page.locator("[data-test=\"password\"]").fill("secret_sauce")
#     page.locator(".submit-button[data-test='login-button']").click()
#     time.sleep(3)


    # page.locator(("input#password"))

def test_XpathExample(page:Page):
    page.goto("https://www.saucedemo.com/")
    page.locator("//*[@id='user-name']").fill("standard_user")
    page.locator("//*[@id='password']").fill("secret_sauce")
    # page.locator("//input[@data-test='login-button' and @name=login-button]").click()
    # page.locator("//input[@id,'login-button']").click()  # if tagname ID contains LOGIN-BUTTON
    page.locator("//input[starts-with(@id,'login')]").click()  # if tagname ID starts with LOGIN-BUTTON
    time.sleep(3)
    page.locator("//div[contains(text(),'Labs') and starts-with(@class,'inventory')]").first.click()
    time.sleep(2)
    # page.locator("(//div[contains(text(),'Labs')])[2]").click()
    page.locator("(//div[contains(text(),'Labs')])[last()]")

def test_shadow_dom(page:Page):
    page.goto("https://developer.salesforce.com/")
    # page.get_by_text("Try for Free").click()
    page.locator('hgf-button', has_text="Try for Free").last.click()
    time.sleep(5)

def test_filter(page:Page):
    page.goto("https://www.saucedemo.com/")
    page.locator("//*[@id='user-name']").fill("standard_user")
    page.locator("//*[@id='password']").fill("secret_sauce")
    page.locator(".inventory-item").filter(has_text="Sauce Labs Bolt T-Shirt").get_by_role("button", name="Add to cart").click()
    time.sleep(3)

def test_assertions(page:Page):
    page.goto("https://www.saucedemo.com/")
    expect(page).to_have_title("Swag Labs")
    expect(page).to_have_url("https://www.saucedemo.com/")
    expect(page).not_to_have_url("lebby.com")
    page.locator("//*[@id='user-name']").fill("standard_user")
    page.locator("//*[@id='password']").fill("secret_sauce")

def test_hard_assertions(page: Page):
    page.goto("https://www.bing.com/account/general?ru")
    expect(page.locator("#enAS")).to_be_checked()
    page.goto("https://www.saucedemo.com/")
    expect(page.locator("#login-button")).to_be_enabled()
    expect(page.locator("#user-name")).to_be_visible()
    expect(page.locator("#user-name")).to_be_editable()
    expect(page).not_to_have_url("lebby.com")
    page.locator("//*[@id='user-name']").fill("standard_user")
    page.locator("//*[@id='password']").fill("secret_sauce")

def test_BrowserNavigations(page: Page):
    page.goto("https://lebyy.com/")
    page.get_by_text("Services").click()
    time.sleep(3)
    page.go_back()
    time.sleep(3)
    page.go_forward()
    time.sleep(3)
    page.reload()
    time.sleep(3)
