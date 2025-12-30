import requests

BASE_URL = "http://localhost:8000"
TASKS_ENDPOINT = f"{BASE_URL}/tasks"
HEADERS = {"Content-Type": "application/json"}
TIMEOUT = 30


def test_post_tasks_endpoint_creates_new_task_with_validation():
    import json

    payload = {
        "title": "Test task for TC005",
        "completed": True
    }

    created_task_id = None
    try:
        response = requests.post(
            TASKS_ENDPOINT, headers=HEADERS, json=payload, timeout=TIMEOUT
        )
        assert response.status_code == 201, f"Expected 201, got {response.status_code}"
        data = response.json()

        # Validate returned JSON schema keys and types
        assert "id" in data, "Response JSON missing 'id'"
        assert isinstance(data["id"], int), "'id' should be int"
        created_task_id = data["id"]

        assert "title" in data, "Response JSON missing 'title'"
        assert data["title"] == payload["title"], "Returned title does not match"

        assert "completed" in data, "Response JSON missing 'completed'"
        # completed can be bool or null, but we sent True so expect True
        assert data["completed"] is True, "Returned completed should be True"

    finally:
        # Clean up, delete the created task if created
        if created_task_id is not None:
            try:
                del_response = requests.delete(
                    f"{TASKS_ENDPOINT}/{created_task_id}", timeout=TIMEOUT
                )
                # Accept 200 or 204 for deletion as valid response
                assert del_response.status_code in [200, 204]
            except Exception:
                pass


test_post_tasks_endpoint_creates_new_task_with_validation()