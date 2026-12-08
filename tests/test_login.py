import allure
import pytest
from playwright.sync_api import Page, expect

URL = "https://www.saucedemo.com/"


@allure.step("Log in with username: {username}")
def login_action(page: Page, username: str, password: str):
    page.goto(URL)
    page.get_by_placeholder("Username").fill(username)
    page.get_by_placeholder("Password").fill(password)
    page.get_by_role("button", name="Login").click()


@pytest.mark.smoke
@allure.feature("Authentication")
@allure.story("Valid Login")
def test_valid_login(page: Page):
    login_action(page, "standard_user", "secret_sauce")
    expect(page.locator(".title")).to_have_text("Products")


@pytest.mark.regression
@allure.feature("Authentication")
@allure.story("Invalid Login")
@pytest.mark.parametrize(
    "username, password, expected_error",
    [
        ("locked_out_user", "secret_sauce", "Sorry, this user has been locked out."),
        ("wrong_user", "wrong_pass", "Username and password do not match"),
    ],
)
def test_invalid_login(page: Page, username: str, password: str, expected_error: str):
    login_action(page, username, password)
    expect(page.locator("[data-test='error']")).to_contain_text(expected_error)


@pytest.mark.regression
@allure.feature("Demo Statuses")
def test_failed_vs_broken_demo(page: Page):
    login_action(page, "standard_user", "secret_sauce")
    # This causes a FAILED status (Red) because expect() fails an assertion:
    expect(page.locator(".title")).to_have_text("Wrong Title On Purpose", timeout=2000)