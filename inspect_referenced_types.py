
import json
from pathlib import Path

# Locate the project directory and saved Contentstack schemas.
BASE_DIR = Path(__file__).resolve().parent
schema_file = BASE_DIR / "output" / "contentstack_schemas.json"

with open(schema_file, "r", encoding="utf-8") as file:
    content_types = json.load(file)

# These UIDs come directly from website_page.page_components.
referenced_uids = [
    "text_component_one",
    "herobanner_component",
    "promo"
]

print("\nREFERENCED CONTENT TYPE SCHEMAS")

for uid in referenced_uids:
    # Find the Content Type matching the reference UID.
    content_type = next(
        (item for item in content_types if item.get("uid") == uid),
        None
    )

    print(f"\n{'=' * 60}")
    print(f"CONTENT TYPE UID: {uid}")
    print("=" * 60)

    if content_type is None:
        print("Content Type not found in the saved schema.")
        continue

    # Print the complete schema so we can inspect all field definitions.
    print(json.dumps(
        content_type.get("schema", []),
        indent=2,
        ensure_ascii=False
    ))
