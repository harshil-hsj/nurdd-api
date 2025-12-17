from fastapi import Request, HTTPException
from fastapi.responses import JSONResponse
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
        return JSONResponse(content={"details":"Session Expired"}, status_code=401)
    except TokenInvalid:
        return JSONResponse(content={"details":"Invalid Token"}, status_code=401)
    except Exception:
        return JSONResponse(content={"details":"Invalid Token"}, status_code=401)
    
    return await call_next(request)
