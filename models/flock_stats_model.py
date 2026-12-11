from pydantic import BaseModel
from typing import Literal


class FlockStatisticsModel(BaseModel):
    flock_id: str
    name: str
    status: Literal["active", "closed"]
    purchase_date: str
    chicks_bought: int
    total_deaths: int
    birds_remaining: int
    eggs_collected: int
    eggs_sold: int
    days_since_purchase: int
    mortality_pct: float
    total_chick_cost: float
    feed_cost: float
    rearing_cost: float
    total_cost: float
    revenue: float
    profit: float
    avg_price_per_egg: float | None
    cost_per_egg: float | None
    avg_eggs_per_day: float | None
    laying_rate_pct: float | None
