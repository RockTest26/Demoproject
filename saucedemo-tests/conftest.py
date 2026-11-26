import pytest
from playwright.sync_api import Page


@pytest.fixture(scope="session")
def browser_context_args(browser_context_args):
    # applies to every test's context
    return {**browser_context_args, "viewport": {"width": 1280, "height": 720}}


@pytest.fixture(scope="session", autouse=True)
def set_test_id(playwright):
    # now page.get_by_test_id("checkout") reads data-test="checkout"
    playwright.selectors.set_test_id_attribute("data-test")


@pytest.fixture(params=[
    ("standard_user","secret_sauce"),
    ("locked_out_user", "secret_sauce"),
])
def login_data(request):
    return request.param


@pytest.fixture
def logged_in_page(page: Page, login_data) -> Page:
    user, password = login_data
    page.goto("/")
    page.get_by_placeholder("Username").fill(user)
    page.get_by_placeholder("Password").fill(password)
    page.get_by_role("button", name="Login").click()
    page.wait_for_url("**/inventory.html")
    return page