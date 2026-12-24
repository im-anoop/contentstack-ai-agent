# Contentstack AI Agent — Phase 1

Reads sample Excel content and a JSON page template. No API calls or publishing.

On Windows PowerShell, from this folder:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
python main.py
```

Edit `input/page_content.xlsx` and `input/page_template.json` to try your own data. The template is a local format, not a Contentstack API schema. Gemini and Contentstack integration are planned for later phases.
