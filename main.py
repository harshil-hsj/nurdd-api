from fastapi import FastAPI
from middleware.middleware import auth_middleware
from auth.auth import router as auth_router
from user.product.product import router as products_router
from dotenv import load_dotenv
load_dotenv()
import os

app = FastAPI()

app.middleware("http")(auth_middleware)

app.include_router(auth_router)
app.include_router(products_router)
