from fastapi import APIRouter
from models.custom_response import CustomResponse
from dependencies.all_dependencies import db, verified
from models.sale_model import SaleRequestModel

sales_router = APIRouter(prefix="/sales")


# add sales
@sales_router.post("/new", operation_id="add_a_new_sale_log")
async def add_new_sale(
    v: verified,
    db: db,
    sale: SaleRequestModel,
):
    try:
        """Insert a new sales log"""
        return await db.recordSale(sale=sale)
    except Exception as e:
        return CustomResponse(
            success=False,
            message=str(e.args).replace("(", "").replace(")", "").replace("\\", ""),
        )


# get sales
@sales_router.get("/all", operation_id="get_all_sales_logs")
async def get_all_sale(
    v: verified,
    db: db,
):
    """Fetch all the saved sales logs"""
    try:
        return await db.getAllSales()
    except Exception as e:
        return CustomResponse(
            success=False,
            message=str(e.args).replace("(", "").replace(")", "").replace("\\", ""),
        )


# update sale
@sales_router.put("/update", operation_id="update_a_sale_log")
async def update_sale(v: verified, db: db, sale: SaleRequestModel):
    """Update details of an existing sale log"""
    try:
        return await db.updateSale(updatedSale=sale)
    except Exception as e:
        return CustomResponse(
            success=False,
            message=str(e.args).replace("(", "").replace(")", "").replace("\\", ""),
        )


# delete sale
@sales_router.delete("/delete/{id}")
async def delete_sale(v: verified, db: db, id: str):
    try:
        return await db.deleteSale(saleId=id)
    except Exception as e:
        return CustomResponse(
            success=False,
            message=str(e.args).replace("(", "").replace(")", "").replace("\\", ""),
        )
