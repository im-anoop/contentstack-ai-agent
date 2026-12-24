
import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

schema_file = BASE_DIR / "output" / "contentstack_schemas.json"

# Load all discovered Contentstack schemas.
schemas = json.loads(
    schema_file.read_text(encoding="utf-8")
)

# Find Website Page.
website_page = next(
    (
        item for item in schemas
        if item.get("uid") == "website_page"
    ),
    None
)

if not website_page:
    raise ValueError("Website Page content type not found.")

# Print the complete content type response.
output_file = BASE_DIR / "output" / "website_page_full.json"

output_file.write_text(
    json.dumps(website_page, indent=2, ensure_ascii=False),
    encoding="utf-8"
)

print("Website Page schema saved to:")
print(output_file)

print("\nCOMPLETE WEBSITE PAGE SCHEMA:\n")

print(
    json.dumps(
        website_page,
        indent=2,
        ensure_ascii=False
    )
)
