import json
from pathlib import Path

from services.contentstack_schema import get_content_types

BASE_DIR = Path(__file__).resolve().parent
output_dir = BASE_DIR / "output"
output_dir.mkdir(exist_ok=True)

content_types = get_content_types()

# Save the full schemas for inspecting fields and modular blocks.
output_file = output_dir / "contentstack_schemas.json"
output_file.write_text(
    json.dumps(content_types, indent=2, ensure_ascii=False),
    encoding="utf-8",
)

print("\nCONTENT TYPES")
for item in content_types:
    print(f"- {item['title']} (UID: {item['uid']})")

print(f"\nSchemas saved to: {output_file}")