from pydantic import BaseModel


class MortalityResponseModel(BaseModel):
    id: str
    flock_id: str
    log_date: str
    deaths_count: int
    cause: str = ""
    notes: str = ""
    created_at: str


class MortalityRequestModel(BaseModel):
    flock_id: str
    log_date: str
    deaths_count: int
    cause: str = ""
    notes: str = ""
