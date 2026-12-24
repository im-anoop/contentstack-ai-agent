import json
from pathlib import Path
from parsers.excel_reader import read_excel
from parsers.template_parser import read_template

# Resolve paths relative to this script, not the terminal's current folder.
BASE_DIR = Path(__file__).resolve().parent
excel_data = read_excel(BASE_DIR / 'input' / 'page_content.xlsx')
template = read_template(BASE_DIR / 'input' / 'page_template.json')
print('EXCEL CONTENT')
print(json.dumps(excel_data, indent=2, default=str))
print('\nPAGE TEMPLATE')
print(json.dumps(template, indent=2))
