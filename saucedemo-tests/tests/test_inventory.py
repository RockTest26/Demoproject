from playwright.sync_api import Page, expect
import pytest

def test_all_products_have_prices(logged_in_page: Page):
    page = logged_in_page
    price_locator = page.locator(".inventory_item_price")

    expect(price_locator).to_have_count(6)          # waits until all 6 rendered

    prices = price_locator.all_inner_texts()        # safe now: the list is ready
    for price in prices:
        assert price.startswith("$"), f"Bad price format: {price!r}"
        
def test_sort_low_to_high(logged_in_page: Page):
    page = logged_in_page
    page.locator(".product_sort_container").select_option("lohi")
    prices = page.locator(".inventory_item_price").all_inner_texts()
    numbers = [float(p.replace("$", "")) for p in prices]
    assert numbers == sorted(numbers)