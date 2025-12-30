import requests

BASE_URL = "http://localhost:8000"
TIMEOUT = 30

def test_post_root_endpoint_redirects_to_tasks_info():
    url = f"{BASE_URL}/"
    headers = {
        "Accept": "application/json"
    }
    try:
        response = requests.post(url, headers=headers, timeout=TIMEOUT)
    except requests.RequestException as e:
        assert False, f"Request failed: {e}"

    assert response.status_code == 200, f"Expected status code 200, got {response.status_code}"

    try:
        json_data = response.json()
    except ValueError:
        assert False, "Response is not valid JSON"

    # Because the schema is not explicitly specified,
    # check that guidance message directs to /tasks endpoint
    # and response is a JSON object
    assert isinstance(json_data, dict), "Response JSON is not an object"
    guidance_strings = [
        "/tasks",
        "use",
        "endpoint",
        "redirect",
        "guidance",
        "task"
    ]
    json_str = str(json_data).lower()
    assert any(phrase in json_str for phrase in guidance_strings), (
        "Response JSON does not contain guidance directing to /tasks endpoint"
    )

test_post_root_endpoint_redirects_to_tasks_info()