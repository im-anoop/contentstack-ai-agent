
import json
from pathlib import Path


# Project root directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Input files
MAPPED_PAGE_FILE = BASE_DIR / "output" / "mapped_page.json"
SCHEMA_FILE = BASE_DIR / "output" / "website_page_full.json"

# Output file
OUTPUT_FILE = BASE_DIR / "output" / "contentstack_entry_payload.json"


def load_json(file_path):
    """Read and return JSON data from a file."""
    with open(file_path, "r", encoding="utf-8") as file:
        return json.load(file)


def find_block_schema(page_schema, block_uid):
    """
    Find a modular block in the Website Page schema
    using its block UID.
    """

    for field in page_schema.get("schema", []):

        if field.get("uid") == "page_components":

            for block in field.get("blocks", []):

                if block.get("uid") == block_uid:
                    return block

    return None


def validate_fields(component_fields, block_schema):
    """
    Validate incoming component fields against
    the actual Contentstack Global Field schema.
    """

    allowed_fields = {
        field["uid"]: field
        for field in block_schema.get("schema", [])
    }

    validated_fields = {}

    for field_uid, value in component_fields.items():

        if field_uid not in allowed_fields:
            raise ValueError(
                f"Unknown field '{field_uid}' in block "
                f"'{block_schema['uid']}'"
            )

        field_schema = allowed_fields[field_uid]

<<<<<<< HEAD
        # Convert Link fields to Contentstack's API structure.
        if field_schema.get("data_type") == "link":

            # Convert a plain URL string into a Link object.
            if isinstance(value, str):
                value = {
                    "title": "",
                    "href": value
=======
        # Convert Link fields to Contentstack's expected structure.
        if field_schema.get("data_type") == "link":

            if isinstance(value, str):
                value = {
                    "title": "",
                    "url": value
>>>>>>> origin/main
                }

            if not isinstance(value, dict):
                raise ValueError(
                    f"Link field '{field_uid}' must be a string or object"
                )

<<<<<<< HEAD
            # Normalize the URL property to href.
            if "url" in value and "href" not in value:
                value = {
                    **value,
                    "href": value["url"]
                }
                value.pop("url", None)

            # Ensure href exists.
            if "href" not in value:
                raise ValueError(
                    f"Link field '{field_uid}' is missing its href"
                )

            # Contentstack expects href to be text.
            if not isinstance(value["href"], str):
                raise ValueError(
                    f"Link field '{field_uid}' href must be text"
                )

            # Keep only the supported Link properties.
            value = {
                "title": value.get("title", ""),
                "href": value["href"]
            }

=======
            if "url" not in value:
                raise ValueError(
                    f"Link field '{field_uid}' is missing its URL"
                )

>>>>>>> origin/main
        validated_fields[field_uid] = value

    return validated_fields


def build_contentstack_payload():

    # Load the mapped Excel content.
    mapped_page = load_json(MAPPED_PAGE_FILE)

    # Load the actual Website Page schema.
    page_schema = load_json(SCHEMA_FILE)

    # Find the mandatory parent title field.
    page_title = mapped_page.get("page_name")

    if not page_title:
        raise ValueError("Page name is required.")

    modular_blocks = []

    # Process each component from the mapped Excel data.
    for component in mapped_page.get("components", []):

        component_name = component.get("component")
        component_fields = component.get("fields", {})

        # Map Excel component name to Contentstack block UID.
        component_mapping = {
            "HeroBanner": "hero_banner"
        }

        block_uid = component_mapping.get(component_name)

        # Ignore components not configured in our first version.
        if not block_uid:
            print(f"Skipping unsupported component: {component_name}")
            continue

        # Discover the block's actual schema.
        block_schema = find_block_schema(page_schema, block_uid)

        if not block_schema:
            raise ValueError(
                f"Block '{block_uid}' not found in Website Page schema."
            )

        # Validate fields against the discovered schema.
        validated_fields = validate_fields(
            component_fields,
            block_schema
        )

        # Construct one Contentstack modular block.
        modular_blocks.append({
            block_uid: validated_fields
        })

    if not modular_blocks:
        raise ValueError("No valid modular blocks found.")

    # Build the final Contentstack entry payload.
    payload = {
        "entry": {
            "title": page_title,
            "page_components": modular_blocks
        }
    }

    # Save generated payload.
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        json.dump(payload, file, indent=4, ensure_ascii=False)

    print("\nContentstack payload generated successfully!")
    print(f"Output: {OUTPUT_FILE}")

    print("\nGenerated payload:")
    print(json.dumps(payload, indent=4, ensure_ascii=False))


if __name__ == "__main__":
    build_contentstack_payload()
