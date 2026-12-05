from fastapi import APIRouter, HTTPException, status
from dependencies.all_dependencies import db, verified
from models.custom_response import CustomResponse
from models.flock_model import FlockRequestModel

flock_router = APIRouter(prefix="/flocks")


# get all flocks
@flock_router.get("/all", response_model=CustomResponse)
async def get_all_flocks(v: verified, db: db):
    try:
        response = await db.fetchAllFlocks(user=v.id)
        return response
    except Exception as e:
        return CustomResponse(
            success=False, message=str(e.args[0] if type(e) else e.args)
        )


# get one flock
@flock_router.get("/one/{id}", response_model=CustomResponse)
async def get_one_flock(v: verified, db: db, id: str):
    try:
        response = await db.fetchSingleFlock(user=v.id, id=id)
        return response
    except Exception as e:
        return CustomResponse(
            success=False, message=str(e.args[0] if type(e) else e.args)
        )


# register flock
@flock_router.post(
    "/register",
    response_model=CustomResponse,
)
async def register_new_flock(v: verified, db: db, new_flock: FlockRequestModel):
    try:
        new_flock.user_id = v.id
        response = await db.registerFlock(user=v.id, flock=new_flock)
        return response
    except Exception as e:
        return CustomResponse(
            success=False, message=str(e.args[0] if type(e) else e.args)
        )


# update flock
@flock_router.put("/update/{id}")
async def update_flock(v: verified, db: db, updated_flock: FlockRequestModel, id: str):
    try:

        response = await db.updateFlock(
            updatedFlock=updated_flock, user=v.id, flockId=id
        )
        return response
    except Exception as e:
        return CustomResponse(
            success=False, message=str(e.args[0] if type(e) else e.args)
        )


# delete flock
@flock_router.delete("/delete/{id}")
async def delete_existing_flock(v: verified, db: db, id: str):
    try:
        response = await db.deleteFlockById(user=v.id, id=id)
        return response
    except Exception as e:

        return CustomResponse(
            success=False, message=str(e.args[0] if type(e) else e.args)
        )
