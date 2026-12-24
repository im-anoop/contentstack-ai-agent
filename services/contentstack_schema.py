import os
from pathlib import Path

import requests
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")

REGION_URLS = {
    "NA": "https://api.contentstack.io",
    "EU": "https://eu-api.contentstack.com",
    "AZURE_NA": "https://azure-na-api.contentstack.com",
    "AZURE_EU": "https://azure-eu-api.contentstack.com",
}



def get_content_types() -> list[dict]:
    # Read Contentstack credentials and region from the .env file.
    api_key = os.getenv("CONTENTSTACK_API_KEY")
    token = os.getenv("CONTENTSTACK_MANAGEMENT_TOKEN")
    region = os.getenv("CONTENTSTACK_REGION", "").strip().upper()

    # Validate credentials.
    if not api_key or not token:
        raise ValueError("Missing API key or management token in .env.")

    # Validate the configured region.
    if region not in REGION_URLS:
        raise ValueError(
            "Invalid CONTENTSTACK_REGION. Use NA, EU, AZURE_NA, or AZURE_EU."
        )

    # Build the Contentstack Management API URL.
    url = f"{REGION_URLS[region]}/v3/content_types"

    headers = {
    "api_key": api_key,
    "authorization": token,
    "branch": os.getenv("CONTENTSTACK_BRANCH", "main")
}

    content_types = []
    total_count = None

    while True:
        # Request up to 100 content types per page.
        # include_count=true asks Contentstack for the total count.
        params = {
            "limit": 100,
            "skip": len(content_types),
            "include_count": "true",
            "include_global_field_schema": "true",
            "include_branch": "true"
        }

        response = requests.get(
            url,
            headers=headers,
            params=params,
            timeout=30
        )

        response.raise_for_status()

        # Read the API response.
        data = response.json()

        # Capture the total count from the first response.
        if total_count is None:
            total_count = data.get("count")
            print(f"\nContentstack API total count: {total_count}")

        # Extract this page of content types.
        batch = data.get("content_types", [])

        print(
            f"Fetched {len(batch)} content types "
            f"(currently collected: {len(content_types) + len(batch)})"
        )

        if not batch:
            break

        content_types.extend(batch)

        # Stop when we have collected the reported total.
        if total_count is not None and len(content_types) >= total_count:
            break

        # Stop if the API returned fewer than the requested page size.
        if len(batch) < 100:
            break

    print(f"\nTotal content types collected: {len(content_types)}")

    if total_count is not None and len(content_types) != total_count:
        print(
            "WARNING: The number collected does not match "
            "the API-reported total."
        )

    return content_types
