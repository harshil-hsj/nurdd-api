from datetime import datetime, timedelta
from jose import jwt, JWTError
import os

def create_token(email: str):
    exp_minutes = int(os.getenv("JWT_EXP_MINUTES"))
    expiration = (datetime.utcnow() + timedelta(1)).timestamp()
    payload = {
        "email": email,
        "exp": int(expiration)  
    }
    token = jwt.encode(payload, os.getenv("JWT_SECRET"), algorithm=os.getenv("JWT_ALGORITHM"))
    return token
