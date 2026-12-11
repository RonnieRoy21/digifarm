from fastapi import APIRouter

from dependencies.all_dependencies import db, verified

from models.custom_response import CustomResponse
from models.daily_sumarry_model import DailySummaryModel
from models.flock_stats_model import FlockStatisticsModel

summary_router = APIRouter(prefix="/summary")


@summary_router.get(
    "/daily/{flockId}",
    operation_id="get_todays_summary_for_specifc_flock",
    summary="Get today's flock summary. A brief report of what actions have been recorded on current date about a certain flock.",
)
async def get_daily_summary(v: verified, db: db, flockId: str):
    """Get today's summary for a flock using its ID."""
    try:
        return await db.fetchDailySummary(flock_id=flockId)
    except Exception as e:
        return CustomResponse(
            success=False,
            message=str(e.args).replace("(", "").replace(")", "").replace("\\", ""),
        )


@summary_router.get(
    "/flock-stats/{flockId}",
    operation_id="all_time_statistics_for_a_flock",
    summary="Get all-time flock statistics",
)
async def get_flock_statistics(v: verified, db: db, flockId: str):
    """Get all-time statistics for a flock using its ID. A collection of the flock's expenses,egg logs,sales and everything else"""
    try:
        return await db.fetchStatistics(flock_id=flockId)
    except Exception as e:
        return CustomResponse(
            success=False,
            message=str(e.args).replace("(", "").replace(")", "").replace("\\", ""),
        )
