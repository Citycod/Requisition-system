from fastapi import FastAPI, HTTPException, Depends, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from pydantic import BaseModel
from typing import List, Optional
import uvicorn

app = FastAPI(
    title="Requisition System API",
    description="Role-based requisition management system",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:3001"],  # React frontend
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Security
security = HTTPBearer()

# Pydantic models
class User(BaseModel):
    id: Optional[int] = None
    username: str
    email: str
    role: str  # admin, manager, employee, etc.
    is_active: bool = True

class Requisition(BaseModel):
    id: Optional[int] = None
    title: str
    description: str
    amount: float
    status: str = "pending"  # pending, approved, rejected
    requested_by: int
    approved_by: Optional[int] = None

# Mock data (in production, use database)
users_db = [
    {"id": 1, "username": "admin", "email": "admin@company.com", "role": "admin", "is_active": True},
    {"id": 2, "username": "manager", "email": "manager@company.com", "role": "manager", "is_active": True},
    {"id": 3, "username": "employee", "email": "employee@company.com", "role": "employee", "is_active": True},
]

requisitions_db = []

@app.get("/")
async def root():
    return {"message": "Requisition System API is running"}

@app.get("/api/health")
async def health_check():
    return {"status": "healthy", "service": "requisition-system-api"}

@app.get("/api/users", response_model=List[User])
async def get_users():
    return users_db

@app.get("/api/users/{user_id}", response_model=User)
async def get_user(user_id: int):
    user = next((user for user in users_db if user["id"] == user_id), None)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user

@app.post("/api/requisitions", response_model=Requisition)
async def create_requisition(requisition: Requisition):
    requisition.id = len(requisitions_db) + 1
    requisitions_db.append(requisition.dict())
    return requisition

@app.get("/api/requisitions", response_model=List[Requisition])
async def get_requisitions():
    return requisitions_db

@app.get("/api/requisitions/{requisition_id}", response_model=Requisition)
async def get_requisition(requisition_id: int):
    requisition = next((req for req in requisitions_db if req["id"] == requisition_id), None)
    if not requisition:
        raise HTTPException(status_code=404, detail="Requisition not found")
    return requisition

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
