
import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

schema_file = BASE_DIR / "output" / "contentstack_schemas.json"

schemas = json.loads(
    schema_file.read_text(encoding="utf-8")
)

# Find the Website Page content type.
website_page = next(
    (
        item for item in schemas
        if item.get("uid") == "website_page"
    ),
    None
)

if not website_page:
    raise ValueError("website_page content type not found.")

# Print the complete modular blocks field.
for field in website_page.get("schema", []):
    if field.get("uid") == "page_components":
        print(
            json.dumps(
                field,
                indent=2,
                ensure_ascii=False
            )
        )
