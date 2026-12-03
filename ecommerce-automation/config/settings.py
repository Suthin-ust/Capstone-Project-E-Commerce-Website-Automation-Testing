"""Centralised configuration. Every value can be overridden with an environment variable."""
import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

# Application under test
BASE_URL = os.getenv("BASE_URL", "https://automationexercise.com").rstrip("/")
API_BASE_URL = os.getenv("API_BASE_URL", "https://automationexercise.com").rstrip("/")

# Browser settings
BROWSER = os.getenv("BROWSER", "chromium")  # chromium | firefox | webkit
HEADLESS = os.getenv("HEADLESS", "true").lower() == "true"
SLOW_MO_MS = int(os.getenv("SLOW_MO_MS", "0"))
DEFAULT_TIMEOUT_MS = int(os.getenv("DEFAULT_TIMEOUT_MS", "15000"))
NAVIGATION_TIMEOUT_MS = int(os.getenv("NAVIGATION_TIMEOUT_MS", "30000"))
VIEWPORT = {"width": 1366, "height": 768}

# API settings
API_TIMEOUT_S = int(os.getenv("API_TIMEOUT_S", "30"))

# Disposable test data
TEST_EMAIL_DOMAIN = os.getenv("TEST_EMAIL_DOMAIN", "example.com")
TEST_PASSWORD = os.getenv("TEST_PASSWORD", "Test@12345")

# Reporting
REPORTS_DIR = BASE_DIR / "reports"
SCREENSHOTS_DIR = REPORTS_DIR / "screenshots"
HTML_REPORT = REPORTS_DIR / "report.html"
