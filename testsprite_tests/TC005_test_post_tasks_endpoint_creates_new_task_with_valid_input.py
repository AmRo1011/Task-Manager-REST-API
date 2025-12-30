import requests

BASE_URL = "http://localhost:8000"
TIMEOUT = 30
HEADERS = {"Content-Type": "application/json"}

def test_post_tasks_endpoint_creates_new_task_with_valid_input():
    payload = {
        "title": "Complete unit testing",
        "completed": True
    }
    task_id = None
    try:
        response = requests.post(
            f"{BASE_URL}/tasks", json=payload, headers=HEADERS, timeout=TIMEOUT
        )
        assert response.status_code == 201, f"Expected status code 201, got {response.status_code}"
        data = response.json()
        assert "id" in data and isinstance(data["id"], int), "Response missing valid 'id'"
        assert data["title"] == payload["title"], f"Title in response '{data['title']}' does not match"
        # completed can be true/false/null, if provided in request it should match
        assert "completed" in data, "'completed' not in response"
        assert data["completed"] == payload["completed"], f"Completed value mismatch: expected {payload['completed']}, got {data['completed']}"
        task_id = data["id"]
    finally:
        # Cleanup: delete the created task if delete endpoint exists or to keep test idempotent
        if task_id is not None:
            try:
                requests.delete(f"{BASE_URL}/tasks/{task_id}", timeout=TIMEOUT)
            except Exception:
                pass

test_post_tasks_endpoint_creates_new_task_with_valid_input()