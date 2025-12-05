from parser import extract_text
from cleaner import clean_text
import sys

if len(sys.argv) < 2:
    print("Usage: python test_cleaner.py <resume_file>")
    sys.exit(1)

resume_path = sys.argv[1]

raw = extract_text(resume_path)
clean = clean_text(raw)

print("\n--- RAW TEXT (first 300 chars) ---\n")
print(raw[:300])

print("\n--- CLEANED TEXT (first 300 chars) ---\n")
print(clean[:300])

with open("cleaned_output.txt", "w", encoding="utf-8") as f:
    f.write(clean)

print("\nSaved cleaned_output.txt\n")
