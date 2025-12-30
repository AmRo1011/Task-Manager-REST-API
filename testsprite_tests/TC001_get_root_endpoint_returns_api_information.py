import requests

def test_get_root_endpoint_returns_api_information():
    url = "http://localhost:8000/"
    headers = {
        "Accept": "application/json"
    }
    timeout = 30
    try:
        response = requests.get(url, headers=headers, timeout=timeout)
        response.raise_for_status()
    except requests.exceptions.RequestException as e:
        assert False, f"Request failed: {e}"

    assert response.status_code == 200, f"Expected status code 200, got {response.status_code}"
    try:
        _ = response.json()  # Just ensure valid JSON
    except ValueError:
        assert False, "Response is not valid JSON"


test_get_root_endpoint_returns_api_information()
