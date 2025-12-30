import requests

BASE_URL = "http://localhost:8000"
TIMEOUT = 30

def test_post_root_endpoint_redirects_to_tasks_info():
    url = f"{BASE_URL}/"
    headers = {
        "Content-Type": "application/json"
    }
    try:
        response = requests.post(url, headers=headers, timeout=TIMEOUT)
    except requests.RequestException as e:
        assert False, f"Request failed: {e}"

    assert response.status_code == 200, f"Expected status code 200, got {response.status_code}"

    try:
        json_data = response.json()
    except ValueError:
        assert False, "Response is not a valid JSON"

    # The response should contain a guidance message to use /tasks endpoint.
    # Check if the message or the information is present somewhere in the JSON.
    guidance_keywords = ["/tasks", "use", "endpoint", "guidance", "redirect"]
    response_text = str(json_data).lower()
    assert any(keyword in response_text for keyword in guidance_keywords), \
        f"Response JSON does not contain expected guidance message: {json_data}"

test_post_root_endpoint_redirects_to_tasks_info()