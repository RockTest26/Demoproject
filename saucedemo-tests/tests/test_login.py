import pytest
from playwright.sync_api import Page, expect


@pytest.mark.parametrize("user, message", [
    ("locked_out_user", "do not match"),
    ("standard_user", "do not match"),   # with a wrong password below
])
def test_login_errors(page: Page, user, message):
    page.goto("/")
    page.get_by_placeholder("Username").fill(user)
    page.get_by_placeholder("Password").fill("wrong_password")
    page.get_by_role("button", name="Login").click()
    expect(page.locator("[data-test='error']")).to_contain_text(message)