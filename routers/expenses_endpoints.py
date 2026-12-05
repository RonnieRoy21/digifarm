from fastapi import APIRouter
from models.custom_response import CustomResponse
from dependencies.all_dependencies import db, verified
from models.flock_expense_model import FlockExpenseRequestModel

expenses_router = APIRouter(prefix="/expenses")


# add expense
@expenses_router.post("/new", response_model=CustomResponse)
async def insert_new_expense(
    v: verified,
    db: db,
    expense: FlockExpenseRequestModel,
):
    try:
        return await db.recordFlockExpense(user=v.id, expense=expense)
    except Exception as e:
        return CustomResponse(
            success=False, message=(e.args[0] if type(e) == "tuple" else e.args)
        )


# get expenses
@expenses_router.get("/all", response_model=CustomResponse)
async def get_all_expense(
    v: verified,
    db: db,
):
    try:
        return await db.fetchAllExpenses()
    except Exception as e:
        return CustomResponse(
            success=False, message=(e.args[0] if type(e) == "tuple" else e.args)
        )


# update expense
@expenses_router.put("/update/{id}", response_model=CustomResponse)
async def update_expense(
    v: verified, db: db, new_expense: FlockExpenseRequestModel, id: str
):
    try:
        return await db.updateExpense(expId=id, updatedExp=new_expense)
    except Exception as e:
        return CustomResponse(
            success=False, message=(e.args[0] if type(e) == "tuple" else e.args)
        )


# delete expense
@expenses_router.delete("/delete/{id}", response_model=CustomResponse)
async def delete_expense(v: verified, db: db, id: str):
    try:
        return await db.deleteExpenseById(expId=id)
    except Exception as e:
        return CustomResponse(
            success=False, message=(e.args[0] if type(e) == "tuple" else e.args)
        )
