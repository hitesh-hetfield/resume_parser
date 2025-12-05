# quick_contact_fix.py
import re, json

# load cleaned text (fallback to parsed_output if cleaned not present)
txt = ""
for name in ("cleaned_output.txt", "parsed_output.txt"):
    try:
        txt = open(name, encoding="utf-8").read()
        break
    except:
        pass

if not txt:
    print("No cleaned_output.txt or parsed_output.txt found in folder.")
    raise SystemExit(1)

# aggressive extractors
emails = re.findall(r'[\w\.-]+@[\w\.-]+\.\w+', txt)
phones = re.findall(r'(\+?\d[\d\-\s\(\)]{7,}\d)', txt)
# linkedin/github patterns
linkedin = re.findall(r'(https?://(?:www\.)?linkedin\.com/[^\s,;]+)', txt, flags=re.I)
github = re.findall(r'(https?://(?:www\.)?github\.com/[^\s,;]+)', txt, flags=re.I)

result = {
    "emails": list(dict.fromkeys(emails)),
    "phones": [re.sub(r'[^\d+]', '', p) for p in list(dict.fromkeys(phones))],
    "linkedin": list(dict.fromkeys(linkedin)),
    "github": list(dict.fromkeys(github))
}

print(json.dumps(result, indent=2, ensure_ascii=False))

# If final_struct.json exists, merge and save
try:
    fs = json.load(open("final_struct.json", encoding="utf-8"))
    fs['emails'] = fs.get('emails', []) or result['emails']
    fs['phones'] = fs.get('phones', []) or result['phones']
    # only add links if not present
    if 'linkedin' not in fs or not fs.get('linkedin'):
        fs['linkedin'] = result['linkedin']
    if 'github' not in fs or not fs.get('github'):
        fs['github'] = result['github']
    open("final_struct_fixed.json", "w", encoding="utf-8").write(json.dumps(fs, indent=2, ensure_ascii=False))
    print("\nWrote final_struct_fixed.json (merged contacts).")
except FileNotFoundError:
    print("\nfinal_struct.json not found — skipping merge step.")
