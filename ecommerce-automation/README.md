# E-Commerce Automation Tests

End-to-end UI and REST API test automation for [automationexercise.com](https://automationexercise.com/), built with **Python, Playwright, Pytest, and pytest-html**. Runs locally and in GitHub Actions, and publishes an HTML report as a workflow artifact.

## Project structure

```
ecommerce-automation/
├── .github/workflows/tests.yml   # CI: installs deps, runs all tests, uploads reports
├── config/settings.py            # Central configuration (URLs, timeouts, browser, paths)
├── pages/                        # Page Object Model
│   ├── base_page.py
│   ├── home_page.py              # Header nav, categories, brands, newsletter
│   ├── login_page.py             # Login and signup entry form
│   ├── signup_page.py            # Account details form and "Account Created!"
│   ├── products_page.py          # Products listing, search, add to cart
│   ├── product_detail_page.py    # Product details, quantity, add to cart
│   └── cart_page.py              # Cart lines, quantity, removal
├── tests/
│   ├── conftest.py               # Fixtures (API client, browser, disposable user), failure screenshots
│   ├── ui/                       # UI scenarios (Playwright)
│   │   ├── test_home_page.py
│   │   ├── test_registration.py
│   │   ├── test_login_logout.py
│   │   ├── test_products.py
│   │   ├── test_cart.py
│   │   ├── test_navigation.py    # Categories and brands
│   │   └── test_subscription.py
│   └── api/                      # REST API scenarios (requests)
│       ├── test_products_api.py
│       ├── test_brands_api.py
│       ├── test_search_api.py
│       ├── test_auth_api.py      # verifyLogin
│       ├── test_account_api.py   # create, update, get by email, delete
│       └── test_unsupported_methods_api.py
├── utils/
│   ├── api_client.py             # requests wrapper (base URL, timeouts, JSON parsing)
│   ├── api_helpers.py            # Account endpoint helpers
│   └── data_factory.py           # Unique, disposable test users
├── pytest.ini
└── requirements.txt
```

## Prerequisites

- Python 3.10 or later
- Internet access to `https://automationexercise.com`

## Installation

```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate

pip install -r requirements.txt
python -m playwright install chromium
```

On Linux you may also need system libraries: `python -m playwright install --with-deps chromium`.

## Running the tests

```bash
# Everything (UI + API), writes reports/report.html
pytest

# API only
pytest -m api

# UI only
pytest -m ui

# One file, or one test
pytest tests/api/test_account_api.py
pytest tests/ui/test_cart.py::test_remove_product_from_cart

# Watch the browser locally
HEADLESS=false SLOW_MO_MS=500 pytest -m ui
```

The HTML report is written to `reports/report.html` (self-contained, so it can be opened directly in a browser). Screenshots of failed UI tests are saved to `reports/screenshots/` and embedded in the report.

## Configuration

Every setting lives in [config/settings.py](config/settings.py) and can be overridden with an environment variable:

| Variable | Default | Purpose |
|---|---|---|
| `BASE_URL` | `https://automationexercise.com` | UI base URL |
| `API_BASE_URL` | `https://automationexercise.com` | API base URL |
| `BROWSER` | `chromium` | `chromium`, `firefox` or `webkit` |
| `HEADLESS` | `true` | Set `false` to see the browser |
| `SLOW_MO_MS` | `0` | Delay between browser actions, in ms |
| `DEFAULT_TIMEOUT_MS` | `15000` | Default Playwright timeout |
| `NAVIGATION_TIMEOUT_MS` | `30000` | Navigation timeout |
| `API_TIMEOUT_S` | `30` | Per-request API timeout |
| `TEST_EMAIL_DOMAIN` | `example.com` | Domain for generated test emails |
| `TEST_PASSWORD` | `Test@12345` | Password for disposable test accounts |

## Test data rules

- Each test creates its own user with a unique email (`qa_<timestamp>_<random>@example.com`). Students never rely on accounts created by others.
- Accounts created by tests are deleted through `DELETE /api/deleteAccount`, including when the test fails.
- No real personal data or payment details are used. Tests never complete a purchase.
- The site is a shared public practice environment. Its data and behaviour may change. When an endpoint or feature is unavailable, the test fails and reports the actual observed response rather than passing.

## API coverage

| # | Scenario | Method | Endpoint | Test file |
|---|---|---|---|---|
| 1 | Get all products | GET | `/api/productsList` | `test_products_api.py` |
| 2 | Get all brands | GET | `/api/brandsList` | `test_brands_api.py` |
| 3 | Search products | POST | `/api/searchProduct` | `test_search_api.py` |
| 4 | Verify login | POST | `/api/verifyLogin` | `test_auth_api.py` |
| 5 | Create user account | POST | `/api/createAccount` | `test_account_api.py` |
| 6 | Update user account | PUT | `/api/updateAccount` | `test_account_api.py` |
| 7 | Delete user account | DELETE | `/api/deleteAccount` | `test_account_api.py` |
| 8 | Get user details by email | GET | `/api/getUserDetailByEmail` | `test_account_api.py` |
| N1 | Search without `search_product` | POST | `/api/searchProduct` | `test_search_api.py` |
| N2 | Login with invalid credentials | POST | `/api/verifyLogin` | `test_auth_api.py` |
| N3 | Login without email or password | POST | `/api/verifyLogin` | `test_auth_api.py` |
| N4 | Unsupported methods (POST `/api/productsList`, PUT `/api/brandsList`) | POST / PUT | see above | `test_unsupported_methods_api.py` |

## UI coverage

| # | Scenario | File |
|---|---|---|
| 1 | Home page loads | `ui/test_home_page.py` |
| 2 | Register a new user | `ui/test_registration.py` |
| 3 | Verify account creation (plus duplicate-email error) | `ui/test_registration.py` |
| 4 | Login with valid credentials | `ui/test_login_logout.py` |
| 5 | Login with invalid credentials | `ui/test_login_logout.py` |
| 6 | Logout | `ui/test_login_logout.py` |
| 7 | Navigate to Products | `ui/test_products.py` |
| 8 | Search and verify results | `ui/test_products.py` |
| 9 | View product details | `ui/test_products.py` |
| 10 | Add product to cart | `ui/test_cart.py` |
| 11 | Verify product details and quantity in cart | `ui/test_cart.py` |
| 12 | Remove product from cart | `ui/test_cart.py` |
| 13 | Navigate product categories | `ui/test_navigation.py` |
| 14 | Navigate product brands | `ui/test_navigation.py` |
| 15 | Newsletter subscription | `ui/test_subscription.py` |

## Continuous integration

[`.github/workflows/tests.yml`](.github/workflows/tests.yml) runs on every push, pull request, or manual dispatch:

1. Installs Python 3.12 and `requirements.txt`.
2. Installs Chromium with its OS dependencies.
3. Runs `pytest` (headless).
4. Uploads `reports/` as the **`test-reports`** artifact, even when tests fail.

To download it: open the workflow run in the **Actions** tab and download `test-reports` from the **Artifacts** section.

## Troubleshooting

- **`SSLError: certificate verify failed` on a corporate network.** Your network re-signs HTTPS traffic with a corporate root CA. The framework uses `truststore` to trust the operating system's certificate store, so the corporate CA is trusted automatically. Do not disable certificate verification. Check that your OS trusts the corporate root certificate.
- **`Executable doesn't exist` from Playwright.** Run `python -m playwright install chromium`.
- **UI tests fail on a selector.** The site may have changed. Check the failure screenshot in `reports/screenshots/` and update the matching page object.
