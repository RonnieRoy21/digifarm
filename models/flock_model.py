from typing import Literal

from pydantic import BaseModel


class FlockResponseModel(BaseModel):
    id: str
    user_id: str
    name: str
    breed: str
    purchase_date: str
    chicks_bought: int
    cost_per_chick: int
    total_chick_cost: int
    notes: str = ""
    status: Literal["active", "closed"] = "active"
    created_at: str


class FlockRequestModel(BaseModel):
    user_id: str | None = None
    name: str
    breed: str
    purchase_date: str
    chicks_bought: int
    cost_per_chick: int
    notes: str = ""
