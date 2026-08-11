"""
==========================================================
JWT Authentication (FastAPI + python-jose)
==========================================================

Flow:

Client Login
     │
     ▼
POST /login
     │
Credentials Verified
     │
     ▼
JWT Token Created
     │
     ▼
Client Stores Token
     │
     ▼
Client sends token in every protected request
(Header)
     │
     ▼
FastAPI verifies token
     │
     ▼
Protected Route Executes
"""

from fastapi import FastAPI, HTTPException, Depends, Header
from jose import jwt
from datetime import datetime, timedelta, timezone

app = FastAPI()

# Secret used to SIGN and VERIFY JWT.
# Keep it secret (usually stored in a .env file).
SECRET_KEY = "mysecret"

# Cryptographic algorithm used while signing the JWT.
ALGORITHM = "HS256"


def create_token(data: dict):

    # Copy payload so original dictionary isn't modified.
    to_encode = data.copy()

    # Token will expire after 30 minutes.
    expire = datetime.now(timezone.utc) + timedelta(minutes=30)

    # Add expiry claim to the payload.
    to_encode.update({
        "exp": expire
    })
    # JWT TOKEN IS CREATED HERE.
    token = jwt.encode(
        to_encode,
        SECRET_KEY,
        algorithm=ALGORITHM
    )
    return token


@app.post("/login")
def login(username: str, password: str):

    if username != "admin" or password != "1234":
        raise HTTPException(
            status_code=401,
            detail="Invalid Username and Password"
        )

    # "sub" (Subject) usually stores username or user id.
    token = create_token({
        "sub": username
    })

    return {
        "access_token": token
    }


def verify_token(token: str = Header(None)):

    # Verifies:
    # - Signature (SECRET_KEY)
    # - Algorithm
    # - Expiry time
    payload = jwt.decode( #decode return's user's data so we store this jwt.decode as payload
        token,
        SECRET_KEY,
        algorithms=[ALGORITHM]
    )

    return payload


@app.get("/secure")
def secure_data(user=Depends(verify_token)):

    # Depends() runs verify_token() before this route.
    # If verification succeeds, payload is stored in 'user'.

    return {
        "message": "Secure Data Accessed",
        "user": user
    }