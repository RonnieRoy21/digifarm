from fastapi import FastAPI, APIRouter
from db.supabase_database import SupabaseDatabase
from dependencies.all_dependencies import db

app = FastAPI(title="DigiFarmAPI")

main_router = APIRouter(prefix="/api/v1")


##   add main router to app

app.include_router(main_router)


###   the other routers add to main router heree


@main_router.post("/signIn")
async def signInWithCode(db: db, number: str):
    response = await db.userSignInWithSMS(phoneNumber=number)
    return response
