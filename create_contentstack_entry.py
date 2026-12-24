
import argparse
import json

from pathlib import Path

from services.contentstack_entry import ContentstackEntryService


# Project paths
BASE_DIR = Path(__file__).resolve().parent

PAYLOAD_FILE = (
    BASE_DIR / "output" /
    "contentstack_entry_payload.json"
)


def main():

    parser = argparse.ArgumentParser(
        description="Create a Contentstack Website Page entry."
    )

    # Actual API creation requires an explicit confirmation flag.
    parser.add_argument(
        "--confirm",
        action="store_true",
        help="Actually create the entry in Contentstack."
    )

    args = parser.parse_args()

    # Load the generated entry payload.
    with open(PAYLOAD_FILE, "r", encoding="utf-8") as file:
        payload = json.load(file)

    print("\nContentstack Entry Payload:")
    print(json.dumps(payload, indent=4, ensure_ascii=False))

    # Without --confirm, only display the payload.
    if not args.confirm:
        print("\nDRY RUN: No API request was made.")
        print("Run with --confirm to create the draft entry.")
        return

    # Initialize Contentstack API service.
    service = ContentstackEntryService()

    # Create the entry.
    result = service.create_entry(payload)

    print("\nContentstack API Response:")
    print(json.dumps(result, indent=4, ensure_ascii=False))


if __name__ == "__main__":
    main()
