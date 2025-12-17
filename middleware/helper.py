from datetime import datetime, timedelta
from jose import jwt, JWTError
import os

class TokenExpired(Exception):
    pass

class TokenInvalid(Exception):
    pass

def verify_token(token: str) -> dict:
    try:
        payload = jwt.decode(token, os.getenv("JWT_SECRET"), algorithms=[os.getenv("JWT_ALGORITHM")])
        exp_time = datetime.utcfromtimestamp(payload.get("exp"))
        #email check
        if datetime.utcnow() > exp_time:
            raise TokenExpired("Token has expired")
        return payload
    except JWTError:
        return TokenInvalid("Invalid token")

