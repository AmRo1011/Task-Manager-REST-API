import requests

BASE_URL = "http://localhost:8000"

def test_get_tasks_endpoint_returns_list_of_tasks():
    url = f"{BASE_URL}/tasks"
    headers = {
        "Accept": "application/json"
    }

    try:
        response = requests.get(url, headers=headers, timeout=30)
        response.raise_for_status()
    except requests.RequestException as e:
        assert False, f"Request to {url} failed: {e}"

    # Check status code
    assert response.status_code == 200, f"Expected status code 200, got {response.status_code}"

    # Check the response format is a JSON list
    try:
        data = response.json()
    except ValueError:
        assert False, "Response is not valid JSON"

    assert isinstance(data, list), f"Expected response to be a list, got {type(data)}"
    # Each item in list should be dict if not empty
    if data:
        for task in data:
            assert isinstance(task, dict), f"Each task should be a dict, got {type(task)}"
            assert "id" in task, "Task missing 'id'"
            assert "title" in task, "Task missing 'title'"
            assert isinstance(task["id"], int), "'id' should be an integer"
            assert isinstance(task["title"], str), "'title' should be a string"
            # completed can be boolean or null (None)
            completed = task.get("completed", False)
            assert completed is None or isinstance(completed, bool), "'completed' should be boolean or null"

test_get_tasks_endpoint_returns_list_of_tasks()