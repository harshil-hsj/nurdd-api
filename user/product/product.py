from fastapi import APIRouter, HTTPException, Query
from fastapi.responses import JSONResponse
from db.db import get_collection
from .schemas import ProductCreate, ProductUpdate

router = APIRouter(prefix="/user/products", tags=["Products"])

collection = get_collection("Products")

@router.post("/")
def create_product(data: ProductCreate):
    existing = collection.find_one({"Title": data.Title})
    if existing:
        raise HTTPException(status_code=409, detail="Product already exists")
    try:
        collection.insert_one(data.model_dump())
    except Exception as e:
        raise HTTPException(status_code=409, detail="Unable to add Product")
    
    response = {"message": "Product created successfully"}
    return JSONResponse(content=response, status_code=200)

@router.patch("/{title}")
def update_product(title: str, data: ProductUpdate):
    update_data = data.model_dump(exclude_unset=True)

    if not update_data:
        raise HTTPException(status_code=400, detail="Nothing to update")
    
    try:
        result = collection.update_one(
            {"Title": title},
            {"$set": update_data}
        )
        if result.matched_count == 0:
            raise HTTPException(status_code=404, detail="Product not found")
    except Exception as e:
        raise HTTPException(status_code=409, detail="Unable to Update Product")
    

    response = {"message": "Product updated successfully"}
    return JSONResponse(content=response, status_code=200)

@router.get("/")
def search_products(
    title: str | None = Query(None),
    type: str | None = Query(None),
    subtype: str | None = Query(None)
):
    query = {}

    if title:
        query["Title"] = {"$regex": title, "$options": "i"}
    if type:
        query["Type"] = type
    if subtype:
        query["SubType"] = subtype

    try:
        products = list(
            collection.find(query, {"_id": 0})
        )
    except Exception as e:
        raise HTTPException(status_code=404, detail="Product not found")

    return products

@router.get("/{title}")
def get_product(title: str):
    try:
        product = collection.find_one(
            {"Title": title},
            {"_id": 0}
        )
    except Exception as e:
        raise HTTPException(status_code=404, detail="Product not found")

    if not product:
        raise HTTPException(status_code=404, detail="Product not found")

    return product

@router.delete("/{title}")
def delete_product(title: str):
    try:
        result = collection.delete_one({"Title": title})
        if result.deleted_count == 0:
            raise HTTPException(status_code=404, detail="Product not found")

    except Exception as e:
        raise HTTPException(status_code=404, detail="Product not found")
        
    response = {"message": "Product deleted successfully"}
    return JSONResponse(content=response, status_code=200)


