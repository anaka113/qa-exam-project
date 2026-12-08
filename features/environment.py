import allure
from playwright.sync_api import sync_playwright


def before_all(context):
    # Start Playwright once for the whole Behave run
    context.playwright = sync_playwright().start()
    # Read custom user parameter (-D browser=firefox), default to chromium
    browser_name = context.config.userdata.get("browser", "chromium")
    headless = context.config.userdata.get("headless", "true").lower() == "true"
    context.browser = getattr(context.playwright, browser_name).launch(headless=headless)


def before_scenario(context, scenario):
    # Create a clean isolated browser context & tab before every scenario
    context.browser_context = context.browser.new_context()
    context.page = context.browser_context.new_page()


def after_scenario(context, scenario):
    # Attach screenshot to Allure if the scenario failed
    if scenario.status == "failed":
        allure.attach(
            context.page.screenshot(),
            name=f"Failed - {scenario.name}",
            attachment_type=allure.attachment_type.PNG,
        )
    context.browser_context.close()


def after_all(context):
    context.browser.close()
    context.playwright.stop()