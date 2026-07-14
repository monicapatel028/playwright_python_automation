import pytest
from playwright.sync_api import sync_playwright
from config.config import BROWSER, HEADLESS, TIMEOUT


@pytest.fixture
def page():
    with sync_playwright() as p:

        if BROWSER == "chromium":
            browser = p.chromium.launch(headless=HEADLESS)

        elif BROWSER == "firefox":
            browser = p.firefox.launch(headless=HEADLESS)

        elif BROWSER == "webkit":
            browser = p.webkit.launch(headless=HEADLESS)

        else:
            raise ValueError(f"Unsupported browser: {BROWSER}")

        context = browser.new_context(
            viewport={"width": 1920, "height": 1080}
        )

        page = context.new_page()

        page.set_default_timeout(TIMEOUT)

        yield page

        context.close()
        browser.close()