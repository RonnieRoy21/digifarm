from fastapi import APIRouter
from models.custom_response import CustomResponse
from dependencies.all_dependencies import db, verified
from models.sale_model import SaleRequestModel

sales_router = APIRouter(prefix="/sales")


# add sales
@sales_router.post("/new")
async def add_new_sale(v: verified, db: db, sale: SaleRequestModel):
    try:
        return await db.recordSale(sale=sale)
    except Exception as e:
        return CustomResponse(
            success=False,
            message=str(e.args).replace("(", "").replace(")", "").replace("\\", ""),
        )


# get sales
@sales_router.get("/all")
async def get_all_sale(
    v: verified,
    db: db,
):
    try:
        return await db.getAllSales()
    except Exception as e:
        return CustomResponse(
            success=False,
            message=str(e.args).replace("(", "").replace(")", "").replace("\\", ""),
        )


# update sale
@sales_router.put("/update")
async def update_sale(v: verified, db: db, sale: SaleRequestModel):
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
