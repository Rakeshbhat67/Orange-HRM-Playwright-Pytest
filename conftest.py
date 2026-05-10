import pytest
from playwright.sync_api import sync_playwright

@pytest.fixture(scope="function")
def page():
    with sync_playwright() as p:
        browser = p.chromium.launch(
            headless=True,
            slow_mo=500
            )
        context = browser.new_context(
            viewport=None
        )

        page = browser.new_page()
        yield page
        browser.close()
