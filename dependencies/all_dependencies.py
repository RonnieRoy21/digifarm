from fastapi import Depends
from typing import Annotated
from supabase import Client

from db.supabase_database import SupabaseDatabase

from config.supabase_config import createClient

## _________database dep

db_client = Annotated[Client, Depends(createClient)]


def get_db(supabase_client: db_client):
    db = SupabaseDatabase(client=supabase_client)
    return db


db = Annotated[SupabaseDatabase, Depends(get_db)]
