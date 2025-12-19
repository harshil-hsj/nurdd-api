REST API's build using FastApi

## Run
pip install -r requirements.txt
uvicorn main:app --reload
Deployed Using render

## Auth
POST /auth/login  -> this checks user credentials and generates an access token with expiry time.

## Products (Bearer Token Required) 

POST   /user/products  -> Add a product to table. Title must not exist in DB.
GET    /user/products  -> Get all products by query from DB.
GET    /user/products/{title} -> Get single product from DB with title.
PATCH  /user/products/{title} -> Patch an existing product in DB.
DELETE /user/products/{title} -> Delete an existing product from DB with title.
