from fastapi import APIRouter

from dependencies.all_dependencies import db, verified

from models.custom_response import CustomResponse
from models.daily_sumarry_model import DailySummaryModel
from models.flock_stats_model import FlockStatisticsModel

summary_router = APIRouter(prefix="/summary")


@summary_router.get("/daily/{flockId}")
async def get_daily_summary(v: verified, db: db, flockId: str):
    try:
        return await db.fetchDailySummary(flock_id=flockId)
    except Exception as e:
        return CustomResponse(
            success=False,
            message=str(e.args).replace("(", "").replace(")", "").replace("\\", ""),
        )


@summary_router.get("/flock-stats/{flockId}")
async def get_flock_statistics(v: verified, db: db, flockId: str):
    try:
        return await db.fetchStatistics(flock_id=flockId)
    except Exception as e:
        return CustomResponse(
            success=False,
            message=str(e.args).replace("(", "").replace(")", "").replace("\\", ""),
        )
