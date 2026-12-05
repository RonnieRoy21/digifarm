from pydantic import BaseModel


class EggLogResponseModel(BaseModel):
    id: str
    flock_id: str
    log_date: str
    eggs_collected: int
    created_at: str


class EggLogRequestModel(BaseModel):
    flock_id: str
    log_date: str
    eggs_collected: int
