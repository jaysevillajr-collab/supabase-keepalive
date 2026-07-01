import os
from supabase import create_client

url = os.getenv("SUPABASE_URL")
key = os.getenv("SUPABASE_KEY")

supabase = create_client(url, key)

supabase.table("alcohol_inventory").select("*").limit(1).execute()

print("Supabase keep-alive ping sent.")
