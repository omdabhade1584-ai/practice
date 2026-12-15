
import os
from datetime import datetime, timedelta, timezone

import mysql.connector
import bcrypt
from dotenv import load_dotenv
from jose import jwt, JWTError
from fastapi import FastAPI, HTTPException, Depends
from fastapi.security import OAuth2PasswordBearer
from pydantic import BaseModel, EmailStr

load_dotenv()

app = FastAPI(title="Login and Register API")

SECRET_KEY = os.getenv("SECRET_KEY", "change-this-secret-key")
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")


# MySQL connection
def get_connection():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST", "localhost"),
        port=3307,
        user=os.getenv("DB_USER", "root"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME", "authentication")
    )

# Request models
class RegisterModel(BaseModel):
    name: str
    email: EmailStr
    password: str


class LoginModel(BaseModel):
    email: EmailStr
    password: str


# Generate JWT token
def create_access_token(email: str):
    expire = datetime.now(timezone.utc) + timedelta(
        minutes=ACCESS_TOKEN_EXPIRE_MINUTES
    )

    payload = {"sub": email, "exp": expire}

    return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)


# Register endpoint
@app.post("/register")
def register(user: RegisterModel):
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    try:
        cursor.execute(
            "SELECT id FROM users WHERE email = %s",
            (user.email.lower(),)
        )

        if cursor.fetchone():
            raise HTTPException(
                status_code=409,
                detail="Email already registered"
            )

        hashed_password = bcrypt.hashpw(
            user.password.encode("utf-8"),
            bcrypt.gensalt()
        ).decode("utf-8")

        cursor.execute(
            """
            INSERT INTO users (name, email, password)
            VALUES (%s, %s, %s)
            """,
            (user.name, user.email.lower(), hashed_password)
        )

        connection.commit()

        return {
            "message": "Registration successful",
            "user_id": cursor.lastrowid
        }

    finally:
        cursor.close()
        connection.close()


# Login endpoint
@app.post("/login")
def login(user: LoginModel):
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    try:
        cursor.execute(
            "SELECT * FROM users WHERE email = %s",
            (user.email.lower(),)
        )

        db_user = cursor.fetchone()

        if not db_user:
            raise HTTPException(
                status_code=401,
                detail="Invalid email or password"
            )

        password_valid = bcrypt.checkpw(
            user.password.encode("utf-8"),
            db_user["password"].encode("utf-8")
        )

        if not password_valid:
            raise HTTPException(
                status_code=401,
                detail="Invalid email or password"
            )

        token = create_access_token(db_user["email"])

        return {
            "message": "Login successful",
            "access_token": token,
            "token_type": "bearer"
        }

    finally:
        cursor.close()
        connection.close()


# Get logged-in user
def get_current_user(token: str = Depends(oauth2_scheme)):
    try:
        payload = jwt.decode(
            token, SECRET_KEY, algorithms=[ALGORITHM]
        )
        email = payload.get("sub")

        if not email:
            raise HTTPException(
                status_code=401,
                detail="Invalid token"
            )

    except JWTError:
        raise HTTPException(
            status_code=401,
            detail="Invalid or expired token"
        )

    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    try:
        cursor.execute(
            "SELECT id, name, email FROM users WHERE email = %s",
            (email,)
        )
        current_user = cursor.fetchone()

        if not current_user:
            raise HTTPException(
                status_code=401,
                detail="User not found"
            )

        return current_user

    finally:
        cursor.close()
        connection.close()


# Protected profile endpoint
@app.get("/profile")
def profile(current_user: dict = Depends(get_current_user)):
    return {
        "message": "Authenticated successfully",
        "user": current_user
    }


@app.get("/")
def home():
    return {"message": "Login and Register API is running"}
