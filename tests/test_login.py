from playwright.sync_api import expect


def test_valid_login(login_page):
    login_page.login("tomsmith", "SuperSecretPassword!")
    expect(login_page.heading).to_have_text("Secure Area")


def test_invalid_login(login_page):
    login_page.login("wronguser", "wrongpassword")
    expect(login_page.message).to_contain_text("Your username is invalid!")