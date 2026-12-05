from pydantic import BaseModel
from typing import Literal


class SaleRequestModel(BaseModel):
    flock_id: str
    sale_date: str
    product: Literal["bird", "eggs", "other"]
    buyer_name: str
    unit_price: str
    quantity: int


class SaleResponseModel(BaseModel):
    id: str
    flock_id: str
    sale_date: str
    product: Literal["bird", "eggs", "other"]
    unit_price: str
    buyer_name: str
    quantity: int
    total_price: int
    created_at: str
