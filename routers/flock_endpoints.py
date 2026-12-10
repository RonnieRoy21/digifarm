from fastapi import APIRouter, HTTPException, status
from dependencies.all_dependencies import db, verified
from models.custom_response import CustomResponse
from models.flock_model import FlockRequestModel

flock_router = APIRouter(prefix="/flocks")


# get all flocks
@flock_router.get(
    "/all",
    response_model=CustomResponse,
    operation_id="list_all_registered_flocks",
    summary="List registered flocks",
)
async def getAllFlocks(v: verified, db: db):
    """List the flocks registered to the authenticated user."""
    try:
        response = await db.fetchAllFlocks(user=v.id)
        return response
    except Exception as e:
        return CustomResponse(
            success=False,
            message=str(e.args).replace("(", "").replace(")", "").replace("\\", ""),
        )


# get one flock
@flock_router.get(
    "/one/{id}",
    response_model=CustomResponse,
    operation_id="get_a_specific_flock_by_id",
    summary="Get a registered flock",
)
async def getOneFlock(v: verified, db: db, id: str):
    """Get details for a registered flock using its ID."""
    try:
        response = await db.fetchSingleFlock(user=v.id, id=id)
        return response
    except Exception as e:
        return CustomResponse(
            success=False,
            message=str(e.args).replace("(", "").replace(")", "").replace("\\", ""),
        )


# register flock
@flock_router.post(
    "/register",
    response_model=CustomResponse,
    operation_id="register_a_new_flock",
    summary="Register a new flock",
)
async def registerNewFlock(v: verified, db: db, new_flock: FlockRequestModel):
    """Register a new flock for the authenticated user."""
    try:
        new_flock.user_id = v.id
        response = await db.registerFlock(user=v.id, flock=new_flock)
        return response
    except Exception as e:
        return CustomResponse(
            success=False,
            message=str(e.args).replace("(", "").replace(")", "").replace("\\", ""),
        )


# update flock
@flock_router.put("/update/{id}")
async def updateFlock(v: verified, db: db, updated_flock: FlockRequestModel, id: str):
    try:

        response = await db.updateFlock(
            updatedFlock=updated_flock, user=v.id, flockId=id
        )
        return response
    except Exception as e:
        return CustomResponse(
            success=False,
            message=str(e.args).replace("(", "").replace(")", "").replace("\\", ""),
        )


# delete flock
@flock_router.delete("/delete/{id}")
async def deleteExistingFlock(v: verified, db: db, id: str):
    try:
        response = await db.deleteFlockById(user=v.id, id=id)
        return response
    except Exception as e:

        return CustomResponse(
            success=False,
            message=str(e.args).replace("(", "").replace(")", "").replace("\\", ""),
        )
