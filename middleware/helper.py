from datetime import datetime, timedelta
from jose import jwt, JWTError, ExpiredSignatureError
import os

class TokenExpired(Exception):
    pass

class TokenInvalid(Exception):
    pass

def verify_token(token: str) -> dict:
    try:
        payload = jwt.decode(
            token,
            os.getenv("JWT_SECRET"),
            algorithms=[os.getenv("JWT_ALGORITHM")]
        )
        return payload

    except ExpiredSignatureError:
        raise TokenExpired("Token expired")

    except JWTError:
        raise TokenInvalid("Invalid token")

