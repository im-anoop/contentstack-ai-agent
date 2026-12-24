
import os
import json
import requests
from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")

region_urls = {
    "NA": "https://api.contentstack.io",
    "EU": "https://eu-api.contentstack.com",
    "AZURE_NA": "https://azure-na-api.contentstack.com",
    "AZURE_EU": "https://azure-eu-api.contentstack.com",
}

api_key = os.getenv("CONTENTSTACK_API_KEY")
token = os.getenv("CONTENTSTACK_MANAGEMENT_TOKEN")
region = os.getenv("CONTENTSTACK_REGION", "").strip().upper()
branch = os.getenv("CONTENTSTACK_BRANCH", "main")

if not api_key or not token:
    raise ValueError("Missing credentials in .env")

if region not in region_urls:
    raise ValueError(f"Invalid region: {region}")

url = f"{region_urls[region]}/v3/global_fields"

headers = {
    "api_key": api_key,
    "authorization": token,
    "branch": branch
}

print("Checking Global Fields API...")
print("Region:", region)
print("Branch:", branch)

response = requests.get(
    url,
    headers=headers,
    params={"include_branch": "true"},
    timeout=30
)

print("\nHTTP STATUS:", response.status_code)

try:
    data = response.json()
    print("\nAPI RESPONSE:")
    print(json.dumps(data, indent=2))

    global_fields = data.get("global_fields", [])
    print("\nTOTAL GLOBAL FIELDS:", len(global_fields))

except ValueError:
    print("\nNon-JSON response:")
    print(response.text[:2000])
