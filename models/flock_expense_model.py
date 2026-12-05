from pydantic import BaseModel, Field
from typing import Literal


class FlockExpenseResponseModel(BaseModel):
    id: str
    flock_id: str
    expense_date: str
    category: Literal["feed", "medicine", "bedding", "labour", "other"]
    description: str = ""
    quantity: int | None = None
    unit: str = ""
    amount: int = Field(gt=0)
    created_at: str


class FlockExpenseRequestModel(BaseModel):
    flock_id: str
    expense_date: str
    category: Literal["feed", "medicine", "bedding", "labour", "other"]
    description: str = ""
    quantity: int | None = None
    unit: str = ""
    amount: int = Field(gt=0)
