from datetime import datetime
from pathlib import Path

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


# How to use the Fixture: Fixture.png
# @pytest.fixture
# def logged_in_page(page: Page):
#     login_page = LoginPage(page)
#     login_page.login(username="Admin", password="admin123")
#     yield page