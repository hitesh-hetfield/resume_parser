from parser import extract_text
from cleaner import clean_text
from splitter import split_into_sections
import sys, json, os

if len(sys.argv) < 2:
    print("Usage: python save_sections.py <resume_file>")
    sys.exit(1)

path = sys.argv[1]
if not os.path.exists(path):
    print("File not found:", path)
    sys.exit(1)

raw = extract_text(path)
clean = clean_text(raw)
sections = split_into_sections(clean)

# Save JSON
with open("sections.json", "w", encoding="utf-8") as f:
    json.dump(sections, f, indent=2, ensure_ascii=False)

print("Saved sections.json with keys:", list(sections.keys()))
