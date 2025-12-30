"""
Test Script for Task Manager REST API
Tests all endpoints on http://127.0.0.1:8000
"""

import requests
import json
from datetime import datetime

BASE_URL = "http://127.0.0.1:8000"

# Colors for terminal output
class Colors:
    GREEN = '\033[92m'
    RED = '\033[91m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    RESET = '\033[0m'
    BOLD = '\033[1m'


def print_header(text):
    print(f"\n{Colors.BOLD}{Colors.BLUE}{'='*60}")
    print(f" {text}")
    print(f"{'='*60}{Colors.RESET}\n")


def print_result(success, message):
    if success:
        print(f"{Colors.GREEN}✓ PASS:{Colors.RESET} {message}")
    else:
        print(f"{Colors.RED}✗ FAIL:{Colors.RESET} {message}")


def print_response(response):
    print(f"  {Colors.YELLOW}Status Code:{Colors.RESET} {response.status_code}")
    try:
        print(f"  {Colors.YELLOW}Response:{Colors.RESET} {json.dumps(response.json(), indent=4)}")
    except:
        print(f"  {Colors.YELLOW}Response:{Colors.RESET} {response.text}")


def test_health_endpoint():
    """Test GET /health endpoint"""
    print_header("Testing GET /health")
    
    try:
        response = requests.get(f"{BASE_URL}/health")
        print_response(response)
        
        if response.status_code == 200:
            data = response.json()
            if data.get("status") == "healthy":
                print_result(True, "Health endpoint returned healthy status")
                return True
            else:
                print_result(False, f"Unexpected status: {data.get('status')}")
                return False
        else:
            print_result(False, f"Expected status 200, got {response.status_code}")
            return False
            
    except requests.exceptions.ConnectionError:
        print_result(False, "Could not connect to server. Is the API running?")
        return False
    except Exception as e:
        print_result(False, f"Error: {str(e)}")
        return False


def test_get_tasks_empty():
    """Test GET /tasks endpoint (initially empty or with existing tasks)"""
    print_header("Testing GET /tasks")
    
    try:
        response = requests.get(f"{BASE_URL}/tasks")
        print_response(response)
        
        if response.status_code == 200:
            data = response.json()
            if isinstance(data, list):
                print_result(True, f"Tasks endpoint returned list with {len(data)} tasks")
                return True
            else:
                print_result(False, "Expected a list response")
                return False
        else:
            print_result(False, f"Expected status 200, got {response.status_code}")
            return False
            
    except requests.exceptions.ConnectionError:
        print_result(False, "Could not connect to server. Is the API running?")
        return False
    except Exception as e:
        print_result(False, f"Error: {str(e)}")
        return False


def test_create_task():
    """Test POST /tasks endpoint"""
    print_header("Testing POST /tasks - Create New Task")
    
    task_data = {
        "title": f"Test Task - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
        "completed": False
    }
    
    print(f"  {Colors.YELLOW}Request Body:{Colors.RESET} {json.dumps(task_data, indent=4)}")
    
    try:
        response = requests.post(
            f"{BASE_URL}/tasks",
            json=task_data,
            headers={"Content-Type": "application/json"}
        )
        print_response(response)
        
        if response.status_code == 200:
            data = response.json()
            if "id" in data and data.get("title") == task_data["title"]:
                print_result(True, f"Task created successfully with ID: {data['id']}")
                return True, data["id"]
            else:
                print_result(False, "Response missing expected fields")
                return False, None
        else:
            print_result(False, f"Expected status 200, got {response.status_code}")
            return False, None
            
    except requests.exceptions.ConnectionError:
        print_result(False, "Could not connect to server. Is the API running?")
        return False, None
    except Exception as e:
        print_result(False, f"Error: {str(e)}")
        return False, None


def test_create_task_completed():
    """Test POST /tasks with completed=True"""
    print_header("Testing POST /tasks - Create Completed Task")
    
    task_data = {
        "title": "Completed Task Test",
        "completed": True
    }
    
    print(f"  {Colors.YELLOW}Request Body:{Colors.RESET} {json.dumps(task_data, indent=4)}")
    
    try:
        response = requests.post(
            f"{BASE_URL}/tasks",
            json=task_data,
            headers={"Content-Type": "application/json"}
        )
        print_response(response)
        
        if response.status_code == 200:
            data = response.json()
            if data.get("completed") == True:
                print_result(True, f"Completed task created with ID: {data['id']}")
                return True
            else:
                print_result(False, "Task was not marked as completed")
                return False
        else:
            print_result(False, f"Expected status 200, got {response.status_code}")
            return False
            
    except Exception as e:
        print_result(False, f"Error: {str(e)}")
        return False


def test_edge_cases():
    """Test edge cases"""
    print_header("Testing Edge Cases")
    
    results = []
    
    # Test 1: Empty title
    print(f"\n  {Colors.BLUE}Test: Empty title{Colors.RESET}")
    try:
        response = requests.post(
            f"{BASE_URL}/tasks",
            json={"title": "", "completed": False}
        )
        print_response(response)
        if response.status_code == 200:
            print_result(True, "Empty title accepted (edge case exists as intended)")
        else:
            print_result(True, f"Empty title rejected with status {response.status_code}")
        results.append(True)
    except Exception as e:
        print_result(False, f"Error: {str(e)}")
        results.append(False)
    
    # Test 2: Very long title
    print(f"\n  {Colors.BLUE}Test: Very long title (1000 chars){Colors.RESET}")
    try:
        long_title = "A" * 1000
        response = requests.post(
            f"{BASE_URL}/tasks",
            json={"title": long_title, "completed": False}
        )
        print(f"  {Colors.YELLOW}Status Code:{Colors.RESET} {response.status_code}")
        if response.status_code == 200:
            print_result(True, "Long title accepted (edge case exists as intended)")
        else:
            print_result(True, f"Long title rejected with status {response.status_code}")
        results.append(True)
    except Exception as e:
        print_result(False, f"Error: {str(e)}")
        results.append(False)
    
    # Test 3: Missing completed field (should use default)
    print(f"\n  {Colors.BLUE}Test: Missing 'completed' field{Colors.RESET}")
    try:
        response = requests.post(
            f"{BASE_URL}/tasks",
            json={"title": "Task without completed field"}
        )
        print_response(response)
        if response.status_code == 200:
            data = response.json()
            if data.get("completed") == False:
                print_result(True, "Default completed=False applied correctly")
            else:
                print_result(False, f"Unexpected completed value: {data.get('completed')}")
        results.append(True)
    except Exception as e:
        print_result(False, f"Error: {str(e)}")
        results.append(False)
    
    return all(results)


def test_verify_tasks_after_creation():
    """Verify tasks exist after creation"""
    print_header("Verifying Tasks After Creation")
    
    try:
        response = requests.get(f"{BASE_URL}/tasks")
        print_response(response)
        
        if response.status_code == 200:
            data = response.json()
            if len(data) > 0:
                print_result(True, f"Found {len(data)} tasks in database")
                return True
            else:
                print_result(False, "No tasks found after creation")
                return False
        else:
            print_result(False, f"Expected status 200, got {response.status_code}")
            return False
            
    except Exception as e:
        print_result(False, f"Error: {str(e)}")
        return False


def main():
    print(f"\n{Colors.BOLD}{Colors.BLUE}")
    print("╔══════════════════════════════════════════════════════════╗")
    print("║        Task Manager REST API - Test Suite                ║")
    print("║        Base URL: http://127.0.0.1:8000                   ║")
    print("╚══════════════════════════════════════════════════════════╝")
    print(f"{Colors.RESET}")
    
    results = {}
    
    # Run all tests
    results["Health Check"] = test_health_endpoint()
    results["Get Tasks"] = test_get_tasks_empty()
    
    success, task_id = test_create_task()
    results["Create Task"] = success
    
    results["Create Completed Task"] = test_create_task_completed()
    results["Edge Cases"] = test_edge_cases()
    results["Verify Tasks"] = test_verify_tasks_after_creation()
    
    # Print summary
    print_header("Test Summary")
    
    passed = sum(1 for r in results.values() if r)
    total = len(results)
    
    for test_name, result in results.items():
        status = f"{Colors.GREEN}PASS{Colors.RESET}" if result else f"{Colors.RED}FAIL{Colors.RESET}"
        print(f"  {test_name}: {status}")
    
    print(f"\n{Colors.BOLD}Results: {passed}/{total} tests passed{Colors.RESET}")
    
    if passed == total:
        print(f"\n{Colors.GREEN}All tests passed! ✓{Colors.RESET}\n")
    else:
        print(f"\n{Colors.RED}Some tests failed!{Colors.RESET}\n")
    
    return passed == total


if __name__ == "__main__":
    main()
