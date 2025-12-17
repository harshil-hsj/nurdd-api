from pydantic import BaseModel
from typing import Optional

class ProductCreate(BaseModel):
    Title: str
    Type: str
    SubType: str
    Description: str
    Details: str


class ProductUpdate(BaseModel):
    Type: Optional[str] = None
    SubType: Optional[str] = None
    Description: Optional[str] = None
    Details: Optional[str] = None
