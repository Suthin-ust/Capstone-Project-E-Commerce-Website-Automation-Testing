"""Builds disposable, uniquely-addressed test users. No real personal data is used."""
import time
import uuid

from config import settings


def unique_email() -> str:
    """Return an email that is unique per run, so students never collide on shared data."""
    return f"qa_{int(time.time())}_{uuid.uuid4().hex[:8]}@{settings.TEST_EMAIL_DOMAIN}"


def build_user(**overrides) -> dict:
    """Return a dict of account fields. Keys match the sign-up form and the API payload."""
    user = {
        "name": "QA Tester",
        "email": unique_email(),
        "password": settings.TEST_PASSWORD,
        "title": "Mr",
        "day": "1",
        "month": "January",
        "year": "1990",
        "first_name": "QA",
        "last_name": "Tester",
        "company": "Automation Lab",
        "address1": "1 Test Street",
        "address2": "Suite 1",
        "country": "Canada",
        "state": "Ontario",
        "city": "Toronto",
        "zipcode": "M5V 1A1",
        "mobile_number": "5555550100",
    }
    user.update(overrides)
    return user
