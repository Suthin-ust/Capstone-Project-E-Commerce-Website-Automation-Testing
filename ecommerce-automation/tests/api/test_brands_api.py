import pytest

from utils.api_client import ApiClient

pytestmark = pytest.mark.api


def test_get_all_brands_returns_brand_list(api_client: ApiClient):
    response = api_client.get("/api/brandsList")

    assert response.status_code == 200
    body = ApiClient.json_body(response)
    assert body["responseCode"] == 200
    brands = body["brands"]
    assert isinstance(brands, list) and brands, "Brand list is empty"
    for brand in brands:
        assert {"id", "brand"} <= brand.keys(), f"Brand entry is missing fields: {brand}"


def test_put_to_brands_list_is_not_supported(api_client: ApiClient):
    response = api_client.put("/api/brandsList")

    body = ApiClient.json_body(response)
    assert body["responseCode"] == 405
    assert body["message"] == "This request method is not supported."
