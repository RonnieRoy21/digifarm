from fastapi import APIRouter
from dependencies.all_dependencies import db, verified

from models.custom_response import CustomResponse
from models.mortality_log import MortalityRequestModel

mortality_router = APIRouter(prefix="/mortality")


# add a death log
@mortality_router.post("/new")
async def insert_new_death(v: verified, db: db, log: MortalityRequestModel):
    try:
        return await db.recordMortalityLog(mortalityLog=log)
    except Exception as e:
        return CustomResponse(
            success=False,
            message=str(e.args).replace("(", "").replace(")", "").replace("\\", ""),
        )


# update death logs
@mortality_router.put("/update/{id}")
async def update_log(v: verified, db: db, id: str, log: MortalityRequestModel):
    try:
        return await db.updateMortalityLog(updatedLog=log, logId=id)
    except Exception as e:
        return CustomResponse(
            success=False,
            message=str(e.args).replace("(", "").replace(")", "").replace("\\", ""),
        )


# get death logs
@mortality_router.get("/all")
async def get_all_death_logs(v: verified, db: db):
    try:
        return await db.getAllMortalityLogs()
    except Exception as e:
        return CustomResponse(
            success=False,
            message=str(e.args).replace("(", "").replace(")", "").replace("\\", ""),
        )


# delete death log
@mortality_router.delete("/delete/{id}")
async def delete_death_log(v: verified, db: db, id: str):
    try:
        return await db.deleteMortalityLog(logId=id)
    except Exception as e:
        return CustomResponse(
            success=False,
            message=str(e.args).replace("(", "").replace(")", "").replace("\\", ""),
        )
