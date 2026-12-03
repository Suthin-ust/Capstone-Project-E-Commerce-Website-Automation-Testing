"""Shared fixtures and hooks: API client, browser/page, disposable users, failure screenshots."""
import base64

import pytest

# Trust the operating system's certificate store (includes corporate root CAs) instead of
# certifi's bundle. TLS verification stays on.
try:
    import truststore

    truststore.inject_into_ssl()
except ImportError:
    pass

from playwright.sync_api import sync_playwright  # noqa: E402

from config import settings  # noqa: E402
from utils.api_client import ApiClient  # noqa: E402
from utils.api_helpers import create_account, delete_account  # noqa: E402
from utils.data_factory import build_user  # noqa: E402

try:
    from pytest_html import extras as html_extras
except ImportError:  # pytest-html is optional at runtime
    html_extras = None


def pytest_sessionstart(session):
    settings.SCREENSHOTS_DIR.mkdir(parents=True, exist_ok=True)


# ---------- API ----------

@pytest.fixture(scope="session")
def api_client() -> ApiClient:
    return ApiClient()


@pytest.fixture
def registered_user(api_client):
    """Create a disposable account through the API, and always delete it afterwards."""
    user = build_user()
    response = create_account(api_client, user)
    assert response.json().get("responseCode") == 201, (
        f"Setup failed: could not create disposable user (HTTP {response.status_code}): {response.text[:200]}"
    )
    yield user
    # Cleanup runs even when the test fails. A 404 here just means the test already deleted the account.
    delete_account(api_client, user["email"], user["password"])


# ---------- Browser ----------

@pytest.fixture(scope="session")
def browser_instance():
    with sync_playwright() as playwright:
        launcher = getattr(playwright, settings.BROWSER)
        browser = launcher.launch(headless=settings.HEADLESS, slow_mo=settings.SLOW_MO_MS)
        yield browser
        browser.close()


@pytest.fixture
def page(browser_instance):
    context = browser_instance.new_context(viewport=settings.VIEWPORT)
    context.set_default_timeout(settings.DEFAULT_TIMEOUT_MS)
    context.set_default_navigation_timeout(settings.NAVIGATION_TIMEOUT_MS)
    page = context.new_page()
    yield page
    context.close()


# ---------- Reporting hook: screenshot on UI test failure ----------

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.when != "call" or not report.failed or "page" not in item.funcargs:
        return

    page = item.funcargs["page"]
    screenshot_path = settings.SCREENSHOTS_DIR / f"{item.name}.png"
    try:
        page.screenshot(path=str(screenshot_path), full_page=True)
    except Exception as exc:  # the browser may already be closed; never mask the real failure
        print(f"\n[screenshot] could not capture screenshot for {item.name}: {exc}")
        return

    if html_extras is not None:
        encoded = base64.b64encode(screenshot_path.read_bytes()).decode()
        report.extras = getattr(report, "extras", []) + [html_extras.png(encoded, name="failure screenshot")]
