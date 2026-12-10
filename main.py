from fastapi import FastAPI, APIRouter
from fastapi_mcp import FastApiMCP
from models.custom_response import CustomResponse
from models.user import SignInDetails

from routers.flock_endpoints import flock_router
from routers.expenses_endpoints import expenses_router
from routers.eggs_endpoints import egg_router
from routers.sales_endpoints import sales_router
from routers.mortality_endpoints import mortality_router
from routers.summary_endpoints import summary_router
from chatbot.my_groq import chatbot_router

from dependencies.all_dependencies import db

main_router = APIRouter(prefix="/api/v1")


@main_router.post("/signUp", response_model=CustomResponse)
async def signUp(db: db, user_credentials: SignInDetails):
    try:
        response = await db.signUpWithEmail(creds=user_credentials)
        return response
    except Exception as e:
        return CustomResponse(success=False, message=e.args)


@main_router.post("/signIn", response_model=CustomResponse)
async def signIn(db: db, credentials: SignInDetails):
    try:
        if not credentials:
            return CustomResponse(
                success=False, message="Unprocessable login credentials"
            )
        response = await db.signInWithEmail(creds=credentials)
        return response
    except Exception as e:
        return CustomResponse(success=False, message=str(e.args))


main_router.include_router(flock_router)
main_router.include_router(expenses_router)
main_router.include_router(egg_router)
main_router.include_router(sales_router)
main_router.include_router(mortality_router)
main_router.include_router(summary_router)
main_router.include_router(chatbot_router)

##   add main router to app
app = FastAPI(title="DigiFarmAPI")
app.include_router(main_router)

mcp = FastApiMCP(
    fastapi=app,
    name="DigiFarm MCP",
    include_operations=[
        "list_all_registered_flocks",
        "get_todays_summary_for_specifc_flock",
        "all_time_statistics_for_a_flock",
        "get_a_specific_flock_by_id",
        "register_a_new_flock",
        "get_all_egg_logs",
        "add_new_egg_log",
        "update_an_existing_egg_log",
        "update_an_expense",
        "retrieve_all_saved_expenses",
        "create_a_new_expense",
        "add_a_new_sale_log",
        "get_all_sales_logs",
        "update_a_sale_log",
    ],
    headers=["authorization"],
)
mcp.mount_http(router=main_router)
