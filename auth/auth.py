from fastapi import APIRouter, HTTPException
from fastapi.responses import JSONResponse
from .helper import create_token
from .schemas import LoginRequest
from db.db import get_collection
import os

router = APIRouter(prefix="/auth", tags=["Auth"])

@router.post("/login")
def login(data: LoginRequest):
    if not data:
        return HTTPException(status_code=400, detail="Bad Request")

    email = data.email
    password = data.password
    print("hello")
    if email is None or password is None:
        return HTTPException(status_code=400, detail="Bad Request")
    
    collection = get_collection(os.getenv("USER_AUTH_TABLE"))
    user = collection.find_one({"Email": email})

    if not user or user["Password"] != password:
        return HTTPException(status_code=401, detail="Invalid credentials")

    token = create_token(email)
    response = {"access_token": token}

    return JSONResponse(content=response, status_code=200)