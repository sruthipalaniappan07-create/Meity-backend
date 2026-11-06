# 🔋 Beginner Battery Management API (Week 5: Backend APIs)

A beginner-friendly, clean backend API project built in Python using **FastAPI**. 

Everything is written simply in **one single file (`main.py`)** with clear beginner comments, using in-memory Python lists and dictionaries instead of complicated database setups.

---

## 📁 Project Files (Super Simple!)

```
battery_backend_api/
│
├── main.py             <-- All code (FastAPI, Models, Auth, and Endpoints in one file!)
├── test_api.py         <-- Quick test script to verify all 14 endpoints work
├── requirements.txt    <-- Only 4 packages needed!
└── README.md           <-- You are here!
```

---

## ⚡ Quick Start (Run in 2 Steps!)

### Step 1: Install packages
Open your terminal in this folder and run:
```bash
pip install -r requirements.txt
```

### Step 2: Start the API
```bash
python main.py
```

You will see:
```text
>>> Starting Beginner Battery Management System API...
>>> Swagger UI Docs: http://127.0.0.1:8000/docs
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
```

Now open your web browser to:
👉 **[http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)**

This is **Swagger UI** — FastAPI creates this interactive website automatically so you can test every API endpoint right from your browser!

---

## 🔑 Default Login Credentials

You can use these accounts to test login:

| Username | Password |
| :--- | :--- |
| `student` | `password123` |
| `admin` | `password123` |

---

## 📚 How Week 5 Topics Are Implemented

Here is where each syllabus topic is in `main.py`:

### 1. HTTP Basics
- **GET**: Used to read/retrieve data (`@app.get("/batteries")`).
- **POST**: Used to create new data (`@app.post("/batteries")` with `status_code=201`).
- **PUT**: Used to update existing data (`@app.put("/batteries/{battery_id}")`).
- **DELETE**: Used to remove data (`@app.delete("/batteries/{battery_id}")` with `status_code=204`).
- **Status Codes**: 
  - `200 OK` (standard success)
  - `201 Created` (successful creation)
  - `204 No Content` (successful deletion)
  - `400 Bad Request` (client input error)
  - `401 Unauthorized` (wrong password or missing token)
  - `404 Not Found` (item doesn't exist)
  - `422 Unprocessable Entity` (Pydantic validation error)

### 2. REST APIs
All URLs represent clear resources:
- `/batteries` represents the collection of batteries.
- `/batteries/1` represents battery with ID 1.
- `/logs` represents system telemetry logs.
- `/settings` represents system safety thresholds.

### 3. JSON
Clients send data as JSON, and FastAPI automatically converts it into Python objects and responds with clean JSON.

### 4. CRUD APIs (Battery Configurations)
- **C**reate: `POST /batteries`
- **R**ead: `GET /batteries` (all) and `GET /batteries/{id}` (single)
- **U**pdate: `PUT /batteries/{id}`
- **D**elete: `DELETE /batteries/{id}`

### 5. FastAPI
FastAPI makes building APIs intuitive:
```python
app = FastAPI(title="Beginner Battery Management API")
```

### 6. Request Validation (Pydantic)
Pydantic ensures the user sends the right types of data:
```python
class BatteryCreate(BaseModel):
    name: str = Field(..., min_length=2)
    capacity_ah: float = Field(..., gt=0)  # Must be greater than 0!
```
If someone sends a negative capacity, FastAPI automatically rejects it with HTTP `422`!

### 7. Error Handling
When something is wrong, we raise an `HTTPException`:
```python
if not found:
    raise HTTPException(status_code=404, detail="Battery not found")
```

### 8. Dependency Injection (`Depends`)
FastAPI's `Depends()` allows protected endpoints to automatically check credentials:
```python
@app.get("/auth/me")
def get_my_profile(current_user: dict = Depends(get_current_user)):
    return current_user
```

### 9. OpenAPI / Swagger
FastAPI automatically generates live interactive documentation and schema definitions at:
- `/docs` (Swagger UI)
- `/redoc` (ReDoc)

### 10. JWT Authentication (JSON Web Tokens)
- `POST /auth/login` checks the username and hashed password.
- If correct, it generates a JWT token using `jwt.encode(payload, SECRET_KEY)`.
- Protected routes require sending this token in the header:
  `Authorization: Bearer <your_token>`

---

## 🧪 Testing the API

To run the automated test script:
```bash
python test_api.py
```

You will see:
```text
============================================================
[TEST] RUNNING BEGINNER API TESTS
============================================================
 [OK] 1. GET / - Home endpoint works!
 [OK] 2. POST /auth/login - Received JWT Token!
 [OK] 3. POST /auth/login - Correctly returns 401 for wrong password!
 [OK] 4. POST /auth/register - Created user (Status 201)!
 [OK] 5. GET /auth/me - Protected route authorized with Bearer token!
 [OK] 6. GET /batteries - Found 2 batteries!
 [OK] 7. POST /batteries - Created battery with ID 3 (Status 201)!
 [OK] 8. GET /batteries/3 - Read single battery details!
 [OK] 9. PUT /batteries/3 - Updated battery voltage to 11.4V!
 [OK] 10. DELETE /batteries/3 - Battery deleted (Status 204 No Content)!
 [OK] 11. GET /batteries/999 - Correctly returned 404 Not Found error!
 [OK] 12. Pydantic validation rejected negative values (Status 422)!
 [OK] 13. POST & GET /logs - Telemetry logged and retrieved!
 [OK] 14. GET & PUT /settings - Settings retrieved and updated!
============================================================
 ALL 14 TESTS PASSED! Project is 100% working.
============================================================
```
