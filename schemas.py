from pydantic import BaseModel
from datetime import datetime

class ProductResponse(BaseModel):
    id: int
    product_name: str
    category: str
    price: float

    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
