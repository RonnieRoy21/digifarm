from supabase import create_async_client, Client
import os
from dotenv import load_dotenv


async def createClient():
    load_dotenv()
    url = os.getenv("supabase_digifarm_url")
    key = os.getenv("supabase_digifarm_key")
    supabase: Client = await create_async_client(supabase_url=url, supabase_key=key)

    yield supabase
