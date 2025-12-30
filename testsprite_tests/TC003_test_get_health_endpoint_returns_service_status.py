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

    assert response.status_code == 200, f"Expected status code 200, got {response.status_code}"

    try:
        json_data = response.json()
    except ValueError:
        assert False, "Response is not valid JSON"

    # Check required fields 'status' and 'service'
    assert isinstance(json_data, dict), "Response JSON is not a dictionary"
    assert "status" in json_data, "'status' field is missing in response"
    assert "service" in json_data, "'service' field is missing in response"

    # Validate that both fields are strings
    assert isinstance(json_data["status"], str), "'status' field is not a string"
    assert isinstance(json_data["service"], str), "'service' field is not a string"

    # Validate 'status' indicates healthy state (as per validation criteria)
    assert json_data["status"].lower() == "healthy", f"Expected status to be 'healthy', got '{json_data['status']}'"

    # Validate 'service' is a non-empty string
    assert json_data["service"].strip(), "'service' field is empty"

# Call the test

test_get_health_endpoint_returns_service_status()
