from behave import given, when, then
from playwright.sync_api import expect


@given("the user opens the SauceDemo login page")
def step_open_login_page(context):
    context.page.goto("https://www.saucedemo.com/")


@when('the user logs in with username "{username}" and password "{password}"')
def step_login(context, username, password):
    context.page.get_by_placeholder("Username").fill(username)
    context.page.get_by_placeholder("Password").fill(password)
    context.page.get_by_role("button", name="Login").click()


@then('the user should be redirected to the "{expected_title}" page')
def step_verify_products_page(context, expected_title):
    expect(context.page.locator(".title")).to_have_text(expected_title)


@then('the error message "{expected_error}" should be displayed')
def step_verify_error_message(context, expected_error):
    expect(context.page.locator("[data-test='error']")).to_contain_text(expected_error)