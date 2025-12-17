from datetime import datetime, timedelta
from jose import jwt, JWTError, ExpiredSignatureError
import os

class TokenExpired(Exception):
    pass

class TokenInvalid(Exception):
    pass

def verify_token(token: str) -> dict:
    try:
        print(token)
        print(int(datetime.utcnow().timestamp()))
        print("SECRET:", os.getenv("JWT_SECRET"))
        print("ALGO:", os.getenv("JWT_ALGORITHM"))
        payload = jwt.decode(
            token,
            os.getenv("JWT_SECRET"),
            algorithms=[os.getenv("JWT_ALGORITHM")]
        )
        print(payload)
        return payload

    except ExpiredSignatureError:
        raise TokenExpired("Token expired")

    except JWTError:
        raise TokenInvalid("Invalid token")

