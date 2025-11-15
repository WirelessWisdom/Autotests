from playwright.sync_api import Page, expect

VALID_USERNAME = "tomsmith"
VALID_PASSWORD = "SuperSecretPassword!"


def test_successful_login(page: Page):

    page.goto("https://the-internet.herokuapp.com/login")
    page.locator("#username").fill(VALID_USERNAME)
    page.locator("#password").fill(VALID_PASSWORD)

    page.locator('button[type="submit"]').click()

    success_banner = page.locator("text=logged into a secure area")
    expect(success_banner).to_be_visible()

    expect(success_banner).to_contain_text("You logged into a secure area!")
