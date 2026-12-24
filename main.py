import json
from pathlib import Path

from parsers.excel_reader import read_excel
from parsers.template_parser import read_template
from parsers.component_mapper import map_components


BASE_DIR = Path(__file__).resolve().parent

# Read the source content and the page's expected component structure.
excel_data = read_excel(BASE_DIR / "input" / "page_content.xlsx")
template = read_template(BASE_DIR / "input" / "page_template.json")

# Group Excel rows into the component structure described by the template.
mapped_data = map_components(excel_data, template)

print("\nMAPPED PAGE CONTENT")
print(json.dumps(mapped_data, indent=2, default=str))

if mapped_data["issues"]:
    print("\nVALIDATION ISSUES")
    for issue in mapped_data["issues"]:
        print(f"- {issue}")
else:
    print("\nSUCCESS: All components mapped successfully!")

# Save the result so later phases can consume it without rerunning the mapping.
output_path = BASE_DIR / "output" / "mapped_page.json"
output_path.parent.mkdir(parents=True, exist_ok=True)
with output_path.open("w", encoding="utf-8") as output_file:
    json.dump(mapped_data, output_file, indent=2, ensure_ascii=False, default=str)

print(f"\nMapped page saved to: {output_path}")
