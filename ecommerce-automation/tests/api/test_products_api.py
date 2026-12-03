import pytest

from utils.api_client import ApiClient

pytestmark = pytest.mark.api

REQUIRED_PRODUCT_FIELDS = {"id", "name", "price", "brand", "category"}


def test_get_all_products_returns_product_list(api_client: ApiClient):
    response = api_client.get("/api/productsList")

    assert response.status_code == 200
    body = ApiClient.json_body(response)
    assert body["responseCode"] == 200
    products = body["products"]
    assert isinstance(products, list) and products, "Product list is empty"
    for product in products:
        missing = REQUIRED_PRODUCT_FIELDS - product.keys()
        assert not missing, f"Product {product.get('id')} is missing fields: {missing}"


def test_post_to_products_list_is_not_supported(api_client: ApiClient):
    response = api_client.post("/api/productsList")

    body = ApiClient.json_body(response)
    assert body["responseCode"] == 405
    assert body["message"] == "This request method is not supported."
