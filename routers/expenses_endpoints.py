from fastapi import APIRouter
from models.custom_response import CustomResponse
from dependencies.all_dependencies import db, verified
from models.flock_expense_model import FlockExpenseRequestModel

expenses_router = APIRouter(prefix="/expenses")


# add expense
@expenses_router.post(
    "/new", response_model=CustomResponse, operation_id="create_a_new_expense"
)
async def insert_new_expense(
    v: verified,
    db: db,
    expense: FlockExpenseRequestModel,
):
    """Record a new expense log"""
    try:
        return await db.recordFlockExpense(user=v.id, expense=expense)
    except Exception as e:
        print()
        return CustomResponse(
            success=False,
            message=str(e.args).replace("(", "").replace(")", "").replace("\\", ""),
        )


# get expenses
@expenses_router.get(
    "/all", response_model=CustomResponse, operation_id="retrieve_all_saved_expenses"
)
async def get_all_expense(
    v: verified,
    db: db,
):
    """List all recorded expenses"""
    try:
        return await db.fetchAllExpenses()
    except Exception as e:
        return CustomResponse(
            success=False,
            message=str(e.args).replace("(", "").replace(")", "").replace("\\", ""),
        )


# update expense
@expenses_router.put(
    "/update/{id}", response_model=CustomResponse, operation_id="update_an_expense"
)
async def update_expense(
    v: verified, db: db, new_expense: FlockExpenseRequestModel, id: str
):
    """Update an existing expense"""
    try:
        return await db.updateExpense(expId=id, updatedExp=new_expense)
    except Exception as e:
        return CustomResponse(
            success=False,
            message=str(e.args).replace("(", "").replace(")", "").replace("\\", ""),
        )


# delete expense
@expenses_router.delete("/delete/{id}", response_model=CustomResponse)
async def delete_expense(v: verified, db: db, id: str):
    try:
        return await db.deleteExpenseById(expId=id)
    except Exception as e:
        return CustomResponse(
            success=False,
            message=str(e.args).replace("(", "").replace(")", "").replace("\\", ""),
        )
