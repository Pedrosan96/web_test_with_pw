import re
from playwright.sync_api import Playwright, sync_playwright, expect


def run(playwright: Playwright) -> None:
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://www.skyscanner.com.mx/sttc/px/captcha-v2/index.html?url=Lw==&uuid=523179f0-1294-11f1-90f8-5b97aaef2844")
    page.get_by_role("combobox", name="Ciudad de México (Cualquiera)").click()
    page.get_by_test_id("clear button").click()
    page.get_by_role("combobox", name="País, ciudad o aeropuerto").click()
    page.get_by_role("combobox", name="País, ciudad o aeropuerto").fill("ciudad de mexi")
    page.get_by_test_id("Ciudad de México (Cualquiera)").get_by_text("Ciudad de M").click()
    page.get_by_role("combobox", name="España (ES)").click()
    page.get_by_test_id("clear button").click()
    page.locator("#destinationInput-label").click()
    page.get_by_role("combobox", name="País, ciudad o aeropuerto").fill("españa")
    page.get_by_test_id("España (ES)").get_by_text("España").click()
    page.get_by_test_id("depart-btn").click()
    page.get_by_role("button", name="Fechas flexibles").click()
    page.get_by_role("button", name="septiembre de 2026 desde $").click()
    page.get_by_test_id("CalendarSearchButton").click()
    page.get_by_test_id("traveller-button").click()
    page.get_by_role("spinbutton", name="Adultos 18 años o más").click()
    page.get_by_role("spinbutton", name="Adultos 18 años o más").fill("2")
    page.get_by_role("button", name="Solicitar").click()
    page.get_by_test_id("desktop-cta").click()

    # ---------------------
    context.close()
    browser.close()


with sync_playwright() as playwright:
    run(playwright)
