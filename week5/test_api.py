"""
Beginner Test Script
Run this script to test all your API endpoints!
Command: python test_api.py
"""

from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def run_tests():
    print("=" * 60)
    print("[TEST] RUNNING BEGINNER API TESTS")
    print("=" * 60)

    # 1. Test Home Endpoint
    res = client.get("/")
    assert res.status_code == 200, "Home endpoint failed"
    print(" [OK] 1. GET / - Home endpoint works!")

    # 2. Test Login (Get JWT Token)
    res = client.post("/auth/login", json={"username": "student", "password": "password123"})
    assert res.status_code == 200, "Login failed"
    token = res.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}
    print(" [OK] 2. POST /auth/login - Received JWT Token!")

    # 3. Test Invalid Login (401 Error)
    res = client.post("/auth/login", json={"username": "student", "password": "wrong"})
    assert res.status_code == 401, "Should reject wrong password"
    print(" [OK] 3. POST /auth/login - Correctly returns 401 for wrong password!")

    # 4. Test Register New User (201 Created)
    res = client.post("/auth/register", json={
        "username": "newbie",
        "email": "newbie@example.com",
        "password": "password123"
    })
    assert res.status_code == 201, "Registration failed"
    print(" [OK] 4. POST /auth/register - Created user (Status 201)!")

    # 5. Test Protected Route (/auth/me)
    res = client.get("/auth/me", headers=headers)
    assert res.status_code == 200, "Protected profile route failed"
    print(" [OK] 5. GET /auth/me - Protected route authorized with Bearer token!")

    # 6. Test GET all Batteries
    res = client.get("/batteries")
    assert res.status_code == 200, "Get batteries failed"
    print(f" [OK] 6. GET /batteries - Found {len(res.json())} batteries!")

    # 7. Test CREATE Battery (POST)
    new_battery = {
        "name": "Robotics Pack",
        "chemistry": "LiPo",
        "capacity_ah": 5.0,
        "voltage": 11.1,
        "status": "active"
    }
    res = client.post("/batteries", json=new_battery, headers=headers)
    assert res.status_code == 201, "Battery creation failed"
    bat_id = res.json()["id"]
    print(f" [OK] 7. POST /batteries - Created battery with ID {bat_id} (Status 201)!")

    # 8. Test READ Battery by ID (GET)
    res = client.get(f"/batteries/{bat_id}")
    assert res.status_code == 200 and res.json()["name"] == "Robotics Pack"
    print(f" [OK] 8. GET /batteries/{bat_id} - Read single battery details!")

    # 9. Test UPDATE Battery (PUT)
    res = client.put(f"/batteries/{bat_id}", json={"voltage": 11.4}, headers=headers)
    assert res.status_code == 200 and res.json()["voltage"] == 11.4
    print(f" [OK] 9. PUT /batteries/{bat_id} - Updated battery voltage to 11.4V!")

    # 10. Test DELETE Battery (DELETE)
    res = client.delete(f"/batteries/{bat_id}", headers=headers)
    assert res.status_code == 204, "Delete battery failed"
    print(f" [OK] 10. DELETE /batteries/{bat_id} - Battery deleted (Status 204 No Content)!")

    # 11. Test 404 Error on Deleted Battery
    res = client.get(f"/batteries/{bat_id}")
    assert res.status_code == 404, "Expected 404 Not Found"
    print(" [OK] 11. GET /batteries/999 - Correctly returned 404 Not Found error!")

    # 12. Test Request Validation (Pydantic 422 Error)
    res = client.post("/batteries", json={"name": "Bad", "capacity_ah": -10.0, "voltage": -5.0}, headers=headers)
    assert res.status_code == 422, "Expected 422 Validation Error"
    print(" [OK] 12. Pydantic validation rejected negative values (Status 422)!")

    # 13. Test Log Ingestion & Retrieval
    log_data = {
        "battery_id": 1,
        "level": "INFO",
        "voltage": 48.9,
        "temperature_c": 27.0,
        "message": "Routine check."
    }
    res = client.post("/logs", json=log_data, headers=headers)
    assert res.status_code == 201, "Log creation failed"
    res = client.get("/logs?battery_id=1")
    assert res.status_code == 200 and len(res.json()) >= 1
    print(" [OK] 13. POST & GET /logs - Telemetry logged and retrieved!")

    # 14. Test Settings (GET & PUT)
    res = client.get("/settings")
    assert res.status_code == 200
    res = client.put("/settings", json={"max_voltage": 55.0}, headers=headers)
    assert res.status_code == 200 and res.json()["settings"]["max_voltage"] == 55.0
    print(" [OK] 14. GET & PUT /settings - Settings retrieved and updated!")

    print("=" * 60)
    print(" ALL 14 TESTS PASSED! Project is 100% working.")
    print("=" * 60)

if __name__ == "__main__":
    run_tests()
