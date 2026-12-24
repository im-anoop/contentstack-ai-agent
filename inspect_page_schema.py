
import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

schema_file = BASE_DIR / "output" / "contentstack_schemas.json"

with open(schema_file, "r", encoding="utf-8") as file:
    content_types = json.load(file)


def inspect_fields(fields, indent=0):
    """Print fields, nested groups and Modular Blocks."""

    for field in fields or []:
        prefix = " " * indent

        print(
            f"{prefix}- {field.get('display_name', 'Unnamed')}"
            f" | UID: {field.get('uid')}"
            f" | Type: {field.get('data_type')}"
            f" | Required: {field.get('mandatory', False)}"
        )

        # Inspect Modular Blocks.
        for block in field.get("blocks", []):
            print(
                f"{prefix}  BLOCK: {block.get('title')}"
                f" | UID: {block.get('uid')}"
            )

            inspect_fields(block.get("schema", []), indent + 4)

        # Inspect nested Group fields.
        inspect_fields(field.get("schema", []), indent + 2)


# Focus on page-related content types and your components.
keywords = [
    "page",
    "hero_banner",
    "text_component"
]

for content_type in content_types:

    uid = content_type.get("uid", "")
    title = content_type.get("title", "")

    if any(keyword in (uid + " " + title).lower()
           for keyword in keywords):

        print("\n" + "=" * 65)
        print(f"CONTENT TYPE: {title}")
        print(f"UID: {uid}")
        print("=" * 65)

        inspect_fields(content_type.get("schema", []))
