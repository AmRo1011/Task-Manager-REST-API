import requests

BASE_URL = "http://localhost:8000"
TIMEOUT = 30

def test_get_tasks_endpoint_returns_all_tasks():
    url = f"{BASE_URL}/tasks"
    try:
        response = requests.get(url, timeout=TIMEOUT)
        response.raise_for_status()
    except requests.RequestException as e:
        assert False, f"Request to {url} failed: {e}"
    assert response.status_code == 200, f"Expected status code 200 but got {response.status_code}"
    try:
        tasks = response.json()
    except ValueError:
        assert False, "Response is not valid JSON"
    assert isinstance(tasks, list), "Response is not a list"


test_get_tasks_endpoint_returns_all_tasks()