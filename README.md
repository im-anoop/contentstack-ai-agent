# Contentstack AI Authoring Agent — Phase 1

This project reads page content from Excel, reads a JSON page template, maps Excel rows into component objects, and reports basic validation issues.

## Project structure

```text
contentstack-ai-agent/
├── input/
│   ├── page_content.xlsx
│   └── page_template.json
├── output/
├── parsers/
│   ├── excel_reader.py
│   ├── template_parser.py
│   └── component_mapper.py
├── main.py
├── requirements.txt
└── .gitignore
```

## Setup (Windows PowerShell)

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
python main.py
```

## Input format

The Excel workbook's active worksheet must contain `component`, `field`, and `value` columns. The JSON template lists the components expected on the page and the fields expected for each component.

The sample workbook includes `HeroBanner` and `TextComponent` data. You can edit it and the template to match your own test page.

## Output

The mapper prints the assembled page JSON and any issues (missing fields, unknown fields/components, or duplicate fields). It also writes the result to `output/mapped_page.json`.

## Current scope

This is a local Phase 1 prototype. It does not yet call Gemini or connect to Contentstack. Contentstack schema discovery and API integration are later phases. Component names in the template are currently local labels; later we will map them to actual Contentstack content type and field UIDs.
