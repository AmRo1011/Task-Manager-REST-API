import requests

BASE_URL = "http://localhost:8000"

def test_get_root_endpoint_returns_api_information():
    url = f"{BASE_URL}/"
    headers = {
        "Accept": "application/json"
    }
    try:
        response = requests.get(url, headers=headers, timeout=30)
        response.raise_for_status()
    except requests.RequestException as e:
        assert False, f"Request to GET / failed: {e}"

    assert response.status_code == 200, f"Expected status code 200, got {response.status_code}"
    try:
        data = response.json()
    except ValueError:
        assert False, "Response content is not valid JSON"

    # Validate keys expected in the API metadata and usage information based on PRD
    expected_meta_keys = {"project", "date", "prepared_by"}
    assert "meta" in data and isinstance(data["meta"], dict), "'meta' key missing or not a dict in response JSON"
    assert expected_meta_keys.issubset(data["meta"].keys()), f"'meta' dictionary keys missing expected keys {expected_meta_keys}"

    # Additional metadata checks (optional)
    assert "product_overview" in data, "'product_overview' key missing in response JSON"
    assert "core_goals" in data and isinstance(data["core_goals"], list), "'core_goals' key missing or not a list"
    assert "key_features" in data and isinstance(data["key_features"], list), "'key_features' key missing or not a list"