"""Helpers for the documented account endpoints. Used by tests and by fixture cleanup."""
from utils.api_client import ApiClient


def _account_form(user: dict) -> dict:
    return {
        "name": user["name"],
        "email": user["email"],
        "password": user["password"],
        "title": user["title"],
        "birth_date": user["day"],
        "birth_month": user["month"],
        "birth_year": user["year"],
        "firstname": user["first_name"],
        "lastname": user["last_name"],
        "company": user["company"],
        "address1": user["address1"],
        "address2": user["address2"],
        "country": user["country"],
        "zipcode": user["zipcode"],
        "state": user["state"],
        "city": user["city"],
        "mobile_number": user["mobile_number"],
    }


def create_account(client: ApiClient, user: dict):
    return client.post("/api/createAccount", data=_account_form(user))


def update_account(client: ApiClient, user: dict):
    return client.put("/api/updateAccount", data=_account_form(user))


def delete_account(client: ApiClient, email: str, password: str):
    return client.delete("/api/deleteAccount", data={"email": email, "password": password})


def get_user_by_email(client: ApiClient, email: str):
    return client.get("/api/getUserDetailByEmail", params={"email": email})


def verify_login(client: ApiClient, email: str | None = None, password: str | None = None):
    data = {}
    if email is not None:
        data["email"] = email
    if password is not None:
        data["password"] = password
    return client.post("/api/verifyLogin", data=data)
