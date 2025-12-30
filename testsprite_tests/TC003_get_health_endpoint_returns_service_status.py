import requests

BASE_URL = "http://localhost:8000"
TIMEOUT = 30

def test_get_health_endpoint_returns_service_status():
    url = f"{BASE_URL}/health"
    headers = {
        "Accept": "application/json"
    }
    try:
        response = requests.get(url, headers=headers, timeout=TIMEOUT)
    except requests.RequestException as e:
        assert False, f"Request to {url} failed with exception: {e}"

    assert response.status_code == 200, f"Expected status code 200 but got {response.status_code}"

    try:
        data = response.json()
    except ValueError:
        assert False, "Response is not valid JSON."

    # Validate the JSON schema according to HealthResponse
    assert isinstance(data, dict), "Response JSON is not an object."

    # Required fields: status (string), service (string)
    assert "status" in data, "'status' field is missing in the response"
    assert "service" in data, "'service' field is missing in the response"
    assert isinstance(data["status"], str), "'status' should be a string"
    assert isinstance(data["service"], str), "'service' should be a string"

test_get_health_endpoint_returns_service_status()