import os
import requests
import sys
from dotenv import load_dotenv

load_dotenv()

cbb_key = os.environ.get('cbb_key')

if not cbb_key:
    raise RuntimeError("Missing api key. Add it to the .env file")

base_url = "https://api.collegebasketballdata.com"
endpoint = "/teams/roster"
teams = f"?team={sys.argv[1]}"
season = f"&season={sys.argv[2]}"

query = ""

def query_combiner():
    if teams:
        query = f"?{teams}"
    query = ""

url = base_url + endpoint + teams + season

headers = {
    "Authorization": f"Bearer {cbb_key}"
}

response = requests.get(url, headers=headers)

print("Status code:", response.status_code)
print("Raw resposne text:")
print(response.text)