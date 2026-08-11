from fastapi import FastAPI, HTTPException, Depends
from jose import jwt, JWTError
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from datetime import datetime, timedelta, timezone
from passlib.context import CryptContext
import os
from dotenv import load_dotenv

app = FastAPI()

# ==========================================================
# JWT CONFIG
# ==========================================================
SECRET_KEY = os.getenv("SECRET_KEY")
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30


# ==========================================================
# PASSWORD HASHING
# ==========================================================
# Passlib manages password hashing.
# bcrypt is the hashing algorithm used here.
# Passwords should be stored as hashes, NOT as plain text.
pwd_context = CryptContext(
    schemes=["bcrypt"],
    deprecated="auto"
)

# ==========================================================
# OAUTH2 SETUP
# ==========================================================

# ⭐ OAuth2PasswordBearer extracts the token from:
# Authorization: Bearer <token>
#
# tokenUrl tells OAuth2 where the client obtains the token.
oauth2_schema = OAuth2PasswordBearer(tokenUrl="login")

# ==========================================================
# DUMMY USER DATABASE
# ==========================================================
fake_user_db = {
    "admin": {
        "username": "admin",

        # Store hashed password instead of "1234".
        "hashed_password": pwd_context.hash("1234")
    }
}

# ==========================================================
# PASSWORD FUNCTIONS
# ==========================================================
def hash_password(password: str):
    # Converts plain password → hash
    return pwd_context.hash(password)

def verify_password(plain_password, hashed_password):
    # Checks whether plain password matches stored hash.
    # We don't decrypt the hash; hashing is one-way.
    return pwd_context.verify(
        plain_password,
        hashed_password
    )

# ==========================================================
# CREATE JWT TOKEN
# ==========================================================
def create_token(data: dict):
    to_encode = data.copy()
    expire = datetime.now(timezone.utc) + timedelta(
        minutes=ACCESS_TOKEN_EXPIRE_MINUTES
    )
    to_encode.update({
        "exp": expire
    })
    token = jwt.encode(
        to_encode,
        SECRET_KEY,
        algorithm=ALGORITHM
    )

    return token

# ==========================================================
# LOGIN API — OAUTH2
# ==========================================================
@app.post("/login")
def login(
    form_data: OAuth2PasswordRequestForm = Depends()
):
    # ⭐ OAuth2PasswordRequestForm receives credentials
    # in the standard OAuth2 form:
    # username + password
    user = fake_user_db.get(form_data.username)
    if not user or not verify_password(
        form_data.password,
        user["hashed_password"]
    ):
        raise HTTPException(
            status_code=400,
            detail="Invalid username or password"
        )
    access_token = create_token({
        "sub": form_data.username
    })
    # ⭐ OAuth2 standard response:
    # access_token → actual token
    # token_type → tells client to use Bearer authentication
    return {
        "access_token": access_token,
        "token_type": "bearer"
    }

# ==========================================================
# VERIFY TOKEN
# ==========================================================
def verify_token(
    token: str = Depends(oauth2_schema)
):
    # ⭐ oauth2_schema automatically extracts the token
    # from: Authorization: Bearer <token>
    #
    # So we don't need to manually read the Header.
    try:
        payload = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM]
        )
        username: str = payload.get("sub")
        if username is None:
            raise HTTPException(
                status_code=401,
                detail="Invalid token"
            )
        return username
    except JWTError:
        raise HTTPException(
            status_code=401,
            detail="Invalid token"
        )

# ==========================================================
# PROTECTED ROUTE
# ==========================================================
@app.get("/protected")
def protected_route(
    username: str = Depends(verify_token)
):
    # ⭐ verify_token() runs before this route.
    # If token is invalid → 401
    # If valid → route executes.
    return {
        "message": "Hello you have access to this protected route!",
        "user": username
    }