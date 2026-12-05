from fastapi import FastAPI, APIRouter

from models.custom_response import CustomResponse
from models.user import SignInDetails

from routers.flock_endpoints import flock_router
from routers.expenses_endpoints import expenses_router
from routers.eggs_endpoints import egg_router
from routers.sales_endpoints import sales_router
from routers.mortality_endpoints import mortality_router
from routers.summary_endpoints import summary_router

from dependencies.all_dependencies import db

app = FastAPI(title="DigiFarmAPI")

main_router = APIRouter(prefix="/api/v1")
main_router.include_router(flock_router)
main_router.include_router(expenses_router)
main_router.include_router(egg_router)
main_router.include_router(sales_router)
main_router.include_router(mortality_router)
main_router.include_router(summary_router)

##   add main router to app

app.include_router(main_router)


###   the other routers add to main router heree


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
