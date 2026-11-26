import re
from playwright.sync_api import Page, expect
import pytest


def test_cart_badge(logged_in_page: Page):
    page = logged_in_page
    badge = page.get_by_test_id("shopping-cart-badge")
    expect(badge).not_to_be_visible()

    page.get_by_test_id("add-to-cart-sauce-labs-backpack").click()
    expect(badge).to_have_text("1")

def test_checkout_flow(logged_in_page: Page):
    page = logged_in_page
    page.get_by_test_id("add-to-cart-sauce-labs-backpack").click()
    page.get_by_test_id("shopping-cart-link").click()
    page.get_by_test_id("checkout").click()
    page.get_by_test_id("firstName").fill("test")
    page.get_by_test_id("lastName").fill("user")
    page.get_by_test_id("postalCode").fill("12345")
    page.get_by_test_id("continue").click()
    page.get_by_test_id("finish").click()
    expect(page.get_by_text("Thank you for your order")).to_be_visible()
    expect(page).to_have_url(re.compile("checkout-complete"))