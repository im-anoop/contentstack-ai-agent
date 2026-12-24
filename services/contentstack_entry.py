
import os
import json
import requests

from pathlib import Path
from dotenv import load_dotenv


# Load environment variables from the project .env file.
BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")


# Contentstack configuration
REGION_URLS = {
    "NA": "https://api.contentstack.io",
    "EU": "https://eu-api.contentstack.com",
    "AZURE_NA": "https://azure-na-api.contentstack.com",
    "AZURE_EU": "https://azure-eu-api.contentstack.com",
}


class ContentstackEntryService:

    def __init__(self):

        # Read credentials securely from .env.
        self.api_key = os.getenv("CONTENTSTACK_API_KEY")
        self.management_token = os.getenv(
            "CONTENTSTACK_MANAGEMENT_TOKEN"
        )

        self.region = os.getenv(
            "CONTENTSTACK_REGION", "AZURE_NA"
        ).upper()

        self.branch = os.getenv(
            "CONTENTSTACK_BRANCH", "main"
        )

        self.content_type_uid = "website_page"

        # Validate configuration before making API requests.
        if not self.api_key:
            raise ValueError("CONTENTSTACK_API_KEY is missing.")

        if not self.management_token:
            raise ValueError(
                "CONTENTSTACK_MANAGEMENT_TOKEN is missing."
            )

        if self.region not in REGION_URLS:
            raise ValueError(
                f"Unsupported Contentstack region: {self.region}"
            )

        self.base_url = REGION_URLS[self.region]

    def create_entry(self, payload, locale="en-us"):

        # Construct the Contentstack Create Entry API URL.
        url = (
            f"{self.base_url}/v3/content_types/"
            f"{self.content_type_uid}/entries"
        )

        # Authentication and branch headers.
        headers = {
            "api_key": self.api_key,
            "authorization": self.management_token,
            "Content-Type": "application/json",
            "branch": self.branch
        }

        # Locale is passed as a query parameter.
        params = {
            "locale": locale
        }

        print("\nSending entry to Contentstack...")
        print(f"Content Type: {self.content_type_uid}")
        print(f"Region: {self.region}")
        print(f"Branch: {self.branch}")
        print(f"Locale: {locale}")

        # Send the request to Contentstack.
        response = requests.post(
            url,
            headers=headers,
            params=params,
            json=payload,
            timeout=30
        )

        # Raise an exception if Contentstack returns an error.
        if not response.ok:
            raise RuntimeError(
                f"Contentstack API Error: {response.status_code}\n"
                f"{response.text}"
            )

        result = response.json()

        # Save the API response for inspection.
        output_file = (
            BASE_DIR / "output" /
            "contentstack_created_entry.json"
        )

        with open(output_file, "w", encoding="utf-8") as file:
            json.dump(
                result,
                file,
                indent=4,
                ensure_ascii=False
            )

        print("\nEntry created successfully!")
        print(f"API response saved to: {output_file}")

        return result
