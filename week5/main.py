"""
================================================================================
WEEK 5: BEGINNER BACKEND APIS - BATTERY MANAGEMENT SYSTEM (BMS)
================================================================================
A simple, beginner-friendly FastAPI application in ONE file!

Topics Demonstrated:
1. HTTP Basics: GET, POST, PUT, DELETE & Status Codes (200, 201, 204, 400, 401, 404, 422)
2. REST APIs: Resource URLs (/users, /batteries, /logs, /settings)
3. JSON: Automatic JSON request reading and response generation
4. CRUD APIs: Create, Read, Update, Delete for battery configurations
5. FastAPI: The modern Python web framework
6. Request Validation: Using Pydantic models (data types, limits, required fields)
7. Error Handling: Using HTTPException with friendly error messages
8. Dependency Injection: Using Depends() for authentication
9. OpenAPI / Swagger: Interactive docs automatically at http://127.0.0.1:8000/docs
10. JWT Authentication: Creating and verifying JSON Web Tokens
================================================================================
"""

import hashlib
from datetime import datetime, timezone, timedelta
from typing import List, Optional
import jwt
from fastapi import FastAPI, HTTPException, status, Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from pydantic import BaseModel, Field

# ==============================================================================
# 1. CREATE FASTAPI APPLICATION
# ==============================================================================
app = FastAPI(
    title="Beginner Battery Management API",
    description="A beginner-friendly REST API for Week 5 Backend APIs.",
    version="1.0.0"
)

# JWT Secret Key and Algorithm (Keep simple for beginners)
SECRET_KEY = "my-super-secret-key-for-beginner-battery-project-12345"
ALGORITHM = "HS256"

# Helper for reading "Bearer <token>" in the Authorization header
security = HTTPBearer()

# ==============================================================================
# 2. IN-MEMORY DATABASE (Simple Python Lists & Dictionaries!)
# ==============================================================================
# Beginners don't need complex database engines yet!
# Plain Python lists and dicts make it easy to see how data is stored and changed.

# Helper function to hash passwords simply using Python's built-in hashlib
def hash_password(password: str) -> str:
    return hashlib.sha256(password.encode()).hexdigest()

# Initial pre-seeded users (password for both is "password123")
users_db = [
    {
        "id": 1,
        "username": "admin",
        "email": "admin@example.com",
        "password_hash": hash_password("password123"),
        "role": "admin"
    },
    {
        "id": 2,
        "username": "student",
        "email": "student@example.com",
        "password_hash": hash_password("password123"),
        "role": "operator"
    }
]

# Initial pre-seeded battery configurations
batteries_db = [
    {
        "id": 1,
        "name": "Home Solar Battery",
        "chemistry": "LiFePO4",
        "capacity_ah": 100.0,
        "voltage": 48.0,
        "status": "active"
    },
    {
        "id": 2,
        "name": "Electric Scooter Pack",
        "chemistry": "Li-ion",
        "capacity_ah": 20.0,
        "voltage": 36.0,
        "status": "active"
    }
]

# Initial telemetry logs
logs_db = [
    {
        "id": 1,
        "battery_id": 1,
        "timestamp": "2026-11-06T10:00:00Z",
        "level": "INFO",
        "voltage": 49.2,
        "temperature_c": 26.5,
        "message": "Normal discharge cycle."
    },
    {
        "id": 2,
        "battery_id": 1,
        "timestamp": "2026-11-06T10:15:00Z",
        "level": "WARNING",
        "voltage": 50.1,
        "temperature_c": 38.0,
        "message": "Temperature slightly high during charging."
    }
]

# System Settings (Thresholds)
settings_db = {
    "max_voltage": 54.0,
    "min_voltage": 42.0,
    "max_temperature_c": 55.0,
    "alert_email": "alerts@batteryapp.local"
}


# ==============================================================================
# 3. PYDANTIC MODELS (Request Validation & Schemas)
# ==============================================================================
# Pydantic checks if the client sends valid data.
# If a client sends a negative capacity or missing field, FastAPI returns 422!

class UserRegister(BaseModel):
    username: str = Field(..., min_length=3, example="new_user")
    email: str = Field(..., example="user@example.com")
    password: str = Field(..., min_length=6, example="secret123")

class UserLogin(BaseModel):
    username: str
    password: str

class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    username: str

class BatteryCreate(BaseModel):
    name: str = Field(..., min_length=2, example="New Battery Pack")
    chemistry: str = Field(default="Li-ion", example="LiFePO4")
    capacity_ah: float = Field(..., gt=0, description="Capacity must be > 0", example=50.0)
    voltage: float = Field(..., gt=0, description="Voltage must be > 0", example=48.0)
    status: str = Field(default="active", example="active")

class BatteryUpdate(BaseModel):
    name: Optional[str] = None
    chemistry: Optional[str] = None
    capacity_ah: Optional[float] = Field(None, gt=0)
    voltage: Optional[float] = Field(None, gt=0)
    status: Optional[str] = None

class LogCreate(BaseModel):
    battery_id: int
    level: str = Field(default="INFO", example="INFO")
    voltage: float = Field(..., gt=0, example=48.5)
    temperature_c: float = Field(..., example=25.0)
    message: str = Field(..., min_length=1, example="Normal reading")

class SettingsUpdate(BaseModel):
    max_voltage: Optional[float] = Field(None, gt=0)
    min_voltage: Optional[float] = Field(None, gt=0)
    max_temperature_c: Optional[float] = None
    alert_email: Optional[str] = None


# ==============================================================================
# 4. JWT AUTHENTICATION HELPERS
# ==============================================================================

def create_access_token(username: str) -> str:
    """Create a signed JWT token that expires in 60 minutes."""
    expire = datetime.now(timezone.utc) + timedelta(minutes=60)
    payload = {"sub": username, "exp": expire}
    return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)

def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(security)) -> dict:
    """
    Dependency Injection:
    This function runs automatically on protected endpoints.
    It reads 'Bearer <token>', decodes it, and finds the user.
    """
    token = credentials.credentials
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username = payload.get("sub")
        if not username:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token")
    except jwt.PyJWTError:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid or expired token")

    # Find user in our simple database
    for user in users_db:
        if user["username"] == username:
            return user

    raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="User not found")


# ==============================================================================
# 5. GENERAL & HOME ENDPOINTS
# ==============================================================================

@app.get("/", tags=["Home"])
def home():
    """Welcome endpoint providing quick links."""
    return {
        "message": "Welcome to Week 5 Beginner Battery API!",
        "interactive_docs": "http://127.0.0.1:8000/docs",
        "default_users": {
            "username": "student",
            "password": "password123"
        }
    }


# ==============================================================================
# 6. USERS & AUTHENTICATION ENDPOINTS
# ==============================================================================

@app.post("/auth/register", status_code=status.HTTP_201_CREATED, tags=["Users & Auth"])
def register(user_data: UserRegister):
    """Register a new user (Demonstrates POST and 201 Created)."""
    # Check if username already exists
    for user in users_db:
        if user["username"] == user_data.username:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Username already exists")

    new_id = len(users_db) + 1
    new_user = {
        "id": new_id,
        "username": user_data.username,
        "email": user_data.email,
        "password_hash": hash_password(user_data.password),
        "role": "operator"
    }
    users_db.append(new_user)

    return {
        "message": "User registered successfully",
        "user_id": new_id,
        "username": user_data.username
    }

@app.post("/auth/login", response_model=TokenResponse, tags=["Users & Auth"])
def login(credentials: UserLogin):
    """Log in and receive a JWT access token."""
    hashed_input = hash_password(credentials.password)

    # Check credentials
    for user in users_db:
        if user["username"] == credentials.username and user["password_hash"] == hashed_input:
            token = create_access_token(user["username"])
            return {"access_token": token, "token_type": "bearer", "username": user["username"]}

    raise HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Incorrect username or password"
    )

@app.get("/auth/me", tags=["Users & Auth"])
def get_my_profile(current_user: dict = Depends(get_current_user)):
    """Protected endpoint: Returns current user profile (Requires JWT Token)."""
    return {
        "id": current_user["id"],
        "username": current_user["username"],
        "email": current_user["email"],
        "role": current_user["role"]
    }


# ==============================================================================
# 7. BATTERY CONFIGURATIONS (CRUD APIS)
# ==============================================================================

# CREATE (POST)
@app.post("/batteries", status_code=status.HTTP_201_CREATED, tags=["Battery Configurations"])
def create_battery(battery: BatteryCreate, current_user: dict = Depends(get_current_user)):
    """CREATE: Add a new battery configuration."""
    new_id = len(batteries_db) + 1
    battery_dict = {
        "id": new_id,
        "name": battery.name,
        "chemistry": battery.chemistry,
        "capacity_ah": battery.capacity_ah,
        "voltage": battery.voltage,
        "status": battery.status
    }
    batteries_db.append(battery_dict)
    return battery_dict

# READ ALL (GET)
@app.get("/batteries", tags=["Battery Configurations"])
def get_all_batteries(status_filter: Optional[str] = None):
    """READ: Retrieve all battery configurations, with optional ?status_filter=active."""
    if status_filter:
        return [b for b in batteries_db if b["status"].lower() == status_filter.lower()]
    return batteries_db

# READ ONE (GET by ID)
@app.get("/batteries/{battery_id}", tags=["Battery Configurations"])
def get_battery(battery_id: int):
    """READ: Retrieve a single battery by ID (Demonstrates 404 Not Found error)."""
    for b in batteries_db:
        if b["id"] == battery_id:
            return b
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Battery not found")

# UPDATE (PUT)
@app.put("/batteries/{battery_id}", tags=["Battery Configurations"])
def update_battery(battery_id: int, updates: BatteryUpdate, current_user: dict = Depends(get_current_user)):
    """UPDATE: Modify an existing battery configuration."""
    for b in batteries_db:
        if b["id"] == battery_id:
            # Update fields that were provided
            if updates.name is not None:
                b["name"] = updates.name
            if updates.chemistry is not None:
                b["chemistry"] = updates.chemistry
            if updates.capacity_ah is not None:
                b["capacity_ah"] = updates.capacity_ah
            if updates.voltage is not None:
                b["voltage"] = updates.voltage
            if updates.status is not None:
                b["status"] = updates.status
            return b

    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Battery not found")

# DELETE (DELETE)
@app.delete("/batteries/{battery_id}", status_code=status.HTTP_204_NO_CONTENT, tags=["Battery Configurations"])
def delete_battery(battery_id: int, current_user: dict = Depends(get_current_user)):
    """DELETE: Remove a battery configuration (Demonstrates 204 No Content)."""
    for index, b in enumerate(batteries_db):
        if b["id"] == battery_id:
            batteries_db.pop(index)
            return None

    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Battery not found")


# ==============================================================================
# 8. LOG RETRIEVAL & TELEMETRY APIS
# ==============================================================================

@app.post("/logs", status_code=status.HTTP_201_CREATED, tags=["Log Retrieval"])
def add_log(log_in: LogCreate, current_user: dict = Depends(get_current_user)):
    """Record a new telemetry or warning log."""
    # Check if target battery exists
    battery_exists = any(b["id"] == log_in.battery_id for b in batteries_db)
    if not battery_exists:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Battery ID {log_in.battery_id} does not exist"
        )

    new_id = len(logs_db) + 1
    new_log = {
        "id": new_id,
        "battery_id": log_in.battery_id,
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "level": log_in.level.upper(),
        "voltage": log_in.voltage,
        "temperature_c": log_in.temperature_c,
        "message": log_in.message
    }
    logs_db.append(new_log)
    return new_log

@app.get("/logs", tags=["Log Retrieval"])
def get_logs(battery_id: Optional[int] = None, level: Optional[str] = None):
    """Retrieve logs with optional filtering by ?battery_id=1 or ?level=WARNING."""
    results = logs_db
    if battery_id is not None:
        results = [l for l in results if l["battery_id"] == battery_id]
    if level is not None:
        results = [l for l in results if l["level"].upper() == level.upper()]
    return results


# ==============================================================================
# 9. SETTINGS MANAGEMENT APIS
# ==============================================================================

@app.get("/settings", tags=["Settings Management"])
def get_settings():
    """Retrieve current system thresholds."""
    return settings_db

@app.put("/settings", tags=["Settings Management"])
def update_settings(updates: SettingsUpdate, current_user: dict = Depends(get_current_user)):
    """Update system thresholds (e.g., max_voltage, max_temperature_c)."""
    # Business logic error check: max_voltage must be greater than min_voltage
    current_min = updates.min_voltage if updates.min_voltage is not None else settings_db["min_voltage"]
    current_max = updates.max_voltage if updates.max_voltage is not None else settings_db["max_voltage"]

    if current_max <= current_min:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="max_voltage must be strictly greater than min_voltage"
        )

    if updates.max_voltage is not None:
        settings_db["max_voltage"] = updates.max_voltage
    if updates.min_voltage is not None:
        settings_db["min_voltage"] = updates.min_voltage
    if updates.max_temperature_c is not None:
        settings_db["max_temperature_c"] = updates.max_temperature_c
    if updates.alert_email is not None:
        settings_db["alert_email"] = updates.alert_email

    return {"message": "Settings updated successfully", "settings": settings_db}


# ==============================================================================
# 10. RUN SCRIPT DIRECTLY (Easy for beginners!)
# ==============================================================================
if __name__ == "__main__":
    import uvicorn
    print("\n" + "=" * 60)
    print(">>> Starting Beginner Battery Management System API...")
    print(">>> Swagger UI Docs: http://127.0.0.1:8000/docs")
    print("=" * 60 + "\n")
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
