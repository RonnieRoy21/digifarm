from pydantic import BaseModel


class DailySummaryModel(BaseModel):
    flock_id: str
    day: str
    eggs_collected: int
    deaths: int
    eggs_sold: int
    revenue: float
    expenses: float
    net: float
