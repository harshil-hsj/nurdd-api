from datetime import datetime, timedelta
from jose import jwt, JWTError
import os

def create_token(email: str):
    payload = {
        "email": email,
        "exp": datetime.utcnow() + timedelta(
            minutes=int(os.getenv("JWT_EXP_MINUTES"))
        )
    }

    return jwt.encode(
        payload,
        os.getenv("JWT_SECRET"),
        algorithm=os.getenv("JWT_ALGORITHM")
    )

def verify_token(token: str):
    try:
        return jwt.decode(
            token,
            os.getenv("JWT_SECRET"),
            algorithms=[os.getenv("JWT_ALGORITHM")]
        )
    except JWTError:
        return None
