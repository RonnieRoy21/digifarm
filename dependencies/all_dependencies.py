from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from typing import Annotated
from supabase import Client
from supabase_auth import User

from db.supabase_database import SupabaseDatabase

from config.supabase_config import createClient

## _________database dep

db_client = Annotated[Client, Depends(createClient)]


def get_db(supabase_client: db_client):
    db = SupabaseDatabase(client=supabase_client)
    return db


db = Annotated[SupabaseDatabase, Depends(get_db)]


my_bearer = HTTPBearer()


async def verify_client(
    db: db, credentials: HTTPAuthorizationCredentials = Depends(my_bearer)
):
    try:
        access_token = credentials.credentials
        if not access_token:
            raise HTTPException(
                detail="Access denied", status_code=status.HTTP_401_UNAUTHORIZED
            )
        response = await db.getUserFromJWT(token=access_token)
        if response.success == False:
            raise HTTPException(
                detail="Invalid or Expired token", status_code=status.HTTP_403_FORBIDDEN
            )
        return response.data
    except Exception:
        raise HTTPException(
            detail="UnAuthorized Access", status_code=status.HTTP_403_FORBIDDEN
        )


verified = Annotated[User, Depends(verify_client)]
