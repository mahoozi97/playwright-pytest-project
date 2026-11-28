import pytest
from playwright.sync_api import sync_playwright
from datetime import datetime
from pathlib import Path


@pytest.fixture(scope="session")
def browser():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        yield browser
        browser.close()


@pytest.fixture
def page(browser):
    page = browser.new_page()
    yield page
    page.close()


@pytest.hookimpl(tryfirst=True)
def pytest_configure(config):
    if config.option.htmlpath:
        return

    name = "all"
    if len(config.args) == 1:
        target = config.args[0].split("::")[0]
        if target.endswith(".py"):
            name = Path(target).stem

    reports = Path("reports")
    reports.mkdir(exist_ok=True)
    stamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    config.option.htmlpath = str(reports / f"{name}-{stamp}.html")


"""
This gives every test a fresh page object using Chromium

Here the fixture browser:
• Starts the browser (Chromium) once per session
• yield lets the test use the browser
• After tests are done, browser is closed

And the fixture page:
• Uses the browser fixture
• Creates a new browser page for each test
• yield page gives the test a fresh tab
• After test, it closes the tab
"""

# log in with each test
# @pytest.fixture
# def login_page(page):
#     return LoginPage(page)