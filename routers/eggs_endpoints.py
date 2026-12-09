from fastapi import APIRouter
from models.custom_response import CustomResponse
from dependencies.all_dependencies import db, verified
from models.egg_log_model import EggLogRequestModel

egg_router = APIRouter(prefix="/eggs")


# add egg log
@egg_router.post("/new", response_model=CustomResponse, operation_id="add_new_egg_log")
async def addEggLog(
    v: verified,
    db: db,
    log: EggLogRequestModel,
):
    try:

        return await db.recordEggLog(log=log)
    except Exception as e:
        return CustomResponse(
            success=False,
            message=str(e.args).replace("(", "").replace(")", "").replace("\\", ""),
        )


# get egg logs
@egg_router.get("/all", response_model=CustomResponse, operation_id="get_all_egg_logs")
async def getEggLogs(
    v: verified,
    db: db,
):
    try:

        return await db.getAllEggLogs()
    except Exception as e:
        return CustomResponse(
            success=False,
            message=str(e.args).replace("(", "").replace(")", "").replace("\\", ""),
        )


# update egg log
@egg_router.put(
    "/update/{id}",
    response_model=CustomResponse,
    operation_id="update_an_existing_egg_log",
)
async def updateEggLog(v: verified, db: db, newLog: EggLogRequestModel, id: str):
    try:

        return await db.updateEggLog(updatedLog=newLog, eggLogId=id)
    except Exception as e:
        return CustomResponse(
            success=False,
            message=str(e.args).replace("(", "").replace(")", "").replace("\\", ""),
        )


# delete egg log
@egg_router.delete("/delete/{id}", response_model=CustomResponse)
async def deleteEggLog(v: verified, db: db, id: str):
    try:

        return await db.deleteEggLog(logId=id)
    except Exception as e:
        return CustomResponse(
            success=False,
            message=str(e.args).replace("(", "").replace(")", "").replace("\\", ""),
        )
