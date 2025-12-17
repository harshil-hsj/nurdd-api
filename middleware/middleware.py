from fastapi import Request, HTTPException
from .helper import verify_token, TokenExpired, TokenInvalid

async def auth_middleware(request: Request, call_next):
    # Allow login endpoint
    if request.url.path.startswith("/auth"):
        print("here")
        return await call_next(request)

    auth = request.headers.get("Authorization")

    if not auth or not auth.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Token missing")

    try:
        token = auth.split(" ")[1]
        payload = verify_token(token)
        #track user activity
    except TokenExpired:
        return HTTPException(status_code=401, detail="Token has expired")
    except TokenInvalid:
        return HTTPException(status_code=401, detail="Invalid token")
    except Exception:
        return HTTPException(status_code=501, detail="Internal Server Error")
    
    return await call_next(request)
