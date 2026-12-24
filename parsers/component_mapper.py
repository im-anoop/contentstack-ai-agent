def map_components(excel_data: list[dict], template: dict) -> dict:
    """Map Excel rows into the component/field structure in the page template."""
    mapped_components = []
    issues = []

    template_components = [item["component"] for item in template["components"]]

    for component_config in template["components"]:
        component_name = component_config["component"]
        expected_fields = component_config["fields"]
        component_fields = {}

        matching_rows = [
            row for row in excel_data
            if row.get("component") == component_name
        ]

        for row in matching_rows:
            field_name = row.get("field")
            field_value = row.get("value")

            if field_name not in expected_fields:
                issues.append(f"Unknown field '{field_name}' in {component_name}")
                continue

            if field_name in component_fields:
                issues.append(f"Duplicate field '{field_name}' in {component_name}")
                continue

            component_fields[field_name] = field_value

        for field in expected_fields:
            if field not in component_fields or component_fields[field] is None:
                issues.append(f"Missing field '{field}' in {component_name}")

        mapped_components.append({
            "component": component_name,
            "fields": component_fields
        })

    for row in excel_data:
        if row.get("component") not in template_components:
            issues.append(f"Unknown component '{row.get('component')}' in Excel")

    return {
        "page_name": template["page_name"],
        "components": mapped_components,
        "issues": issues
    }
