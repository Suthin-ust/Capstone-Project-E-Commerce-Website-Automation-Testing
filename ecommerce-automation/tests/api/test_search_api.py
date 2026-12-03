import re

import pytest

from utils.api_client import ApiClient

pytestmark = pytest.mark.api


def _normalise(text: str) -> str:
    """Ignore case, spaces and hyphens so 'T-Shirt' matches 'tshirt'."""
    return re.sub(r"[\s\-]", "", text.lower())


@pytest.mark.parametrize("term", ["top", "tshirt"])
def test_search_product_returns_matching_products(api_client: ApiClient, term):
    # The site's search is fuzzy (e.g. 'top' also returns shirts), so assert that results exist
    # and that at least one of them actually contains the search term.
    response = api_client.post("/api/searchProduct", data={"search_product": term})

    assert response.status_code == 200
    body = ApiClient.json_body(response)
    assert body["responseCode"] == 200
    products = body["products"]
    assert products, f"No products returned for {term!r}"
    assert any(_normalise(term) in _normalise(p["name"]) for p in products), (
        f"No returned product name contains {term!r}: {[p['name'] for p in products]}"
    )


def test_search_product_without_search_parameter_returns_400(api_client: ApiClient):
    response = api_client.post("/api/searchProduct")

    body = ApiClient.json_body(response)
    assert body["responseCode"] == 400
    assert "search_product parameter is missing" in body["message"]
