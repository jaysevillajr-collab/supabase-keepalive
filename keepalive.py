from supabase import create_client

url = "https://cdgdaoghttrwrseklgek.supabase.co"
key = "sb_publishable_yBJBoRHS22y75A6fSDyivw_YvtNp59A"

supabase = create_client(url, key)

supabase.table("alcohol_inventory").select("*").limit(1).execute()

print("Supabase keep-alive ping sent.")
