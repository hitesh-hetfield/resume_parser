import json
import re
from datetime import datetime

# Helper: parse year from strings like "Sep 24 - Sep 25" or "Dec 20 - Aug 23"
def extract_year(text):
    if not text: 
        return None
    m = re.search(r'(\b19|20)?\d{2}\b', text)
    if m:
        return m.group(0)
    # fallback for two-digit years like 'Sep 24' -> assume 20xx
    m2 = re.search(r'\b(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)\s*(\d{2})\b', text, re.I)
    if m2:
        yy = m2.group(1)
        # make reasonable assumption: 20xx for 00-30 -> 2000-2030 else 1900s not expected
        prefix = '20' if int(yy) <= 30 else '19'
        return prefix + yy
    return None

def join_bullets_as_description(bullets):
    if not bullets: return ""
    return " ".join([b.rstrip('.') + "." for b in bullets])

# load best-available final struct
candidates = [
    "final_struct_with_skills.json",
    "final_struct_with_name.json",
    "final_struct_with_clusters.json",
    "final_struct_fixed_2.json",
    "final_struct_fixed.json",
    "final_struct.json"
]
data = {}
for fn in candidates:
    try:
        data = json.load(open(fn, encoding="utf-8"))
        print("Loaded", fn)
        break
    except Exception:
        continue

if not data:
    raise SystemExit("No intermediate final_struct file found. Run pipeline steps first.")

# Build contact block
contact = {
    "name": data.get("ml_detected_name") or (data.get("name") if data.get("name") else None),
    "emails": data.get("emails", []),
    "phones": data.get("phones", [])
}

# Education: try to use normalized education if present
edu_out = []
if "education" in data and isinstance(data["education"], list):
    # if already normalized as objects (degree+institution)
    first = data["education"]
    # Heal both formats: if items are dicts vs strings
    if first and isinstance(first[0], dict):
        for e in first:
            edu_out.append({
                "degree": e.get("degree") or e.get("raw") or None,
                "institution": e.get("institution") or None,
                "graduation_year": extract_year(e.get("raw","") or e.get("degree","") or "")
            })
    else:
        # heuristics: group pairs where possible
        parts = data["education"]
        # group in twos if seems fragmented
        for i in range(0, len(parts), 2):
            degree = parts[i]
            inst = parts[i+1] if i+1 < len(parts) else None
            edu_out.append({
                "degree": degree,
                "institution": inst,
                "graduation_year": extract_year(degree + " " + (inst or ""))
            })

# Work experience: expected in data['experience'] as list of {company, title, bullets}
we_out = []
for job in data.get("experience", []):
    company = job.get("company") or job.get("org") or None
    position = job.get("title") or job.get("position") or None
    bullets = job.get("bullets", []) or []
    # description join
    desc = join_bullets_as_description(bullets)
    duration = None
    # look into ml_clusters job_headers to find duration if present
    headers = data.get("ml_clusters", {}).get("job_headers", [])
    # find header that contains company name
    matched_header = None
    for h in headers:
        if company and company.lower() in h.lower():
            matched_header = h
            break
    if matched_header:
        # try to extract the date range substring after company
        m = re.search(r'\b(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)\b.*', matched_header, flags=re.I)
        if m:
            duration = m.group(0).strip()
        else:
            # fallback: take last numeric tokens
            duration = matched_header.split()[-4:]
            duration = " ".join(duration)
    we_out.append({
        "company": company,
        "position": position,
        "duration": duration,
        "description": desc,
        "bullets": bullets
    })

# Skills: combine rule-based and ML-detected
skills = []
# rule-based normalized skills if present
if data.get("skills"):
    # if skills are list of phrases, flatten and split by commas/pipes
    for s in data.get("skills", []):
        parts = [p.strip() for p in re.split(r',|\||;', s) if p.strip()]
        for p in parts:
            if p not in skills:
                skills.append(p)
# add ml_detected_skills
for ms in data.get("ml_detected_skills", []):
    if ms not in skills:
        skills.append(ms)

# Projects and certifications
projects = data.get("projects", []) or []
certs = data.get("certifications", []) or []
# normalize certifications: split on '*' or newline
c_norm = []
for c in certs:
    for p in re.split(r'\*|\n|;', c):
        if p.strip() and p.strip() not in c_norm:
            c_norm.append(p.strip())

# Final assembly
final = {
    "contact": contact,
    "education": edu_out,
    "work_experience": we_out,
    "skills": skills,
    "ml_detected_skills": data.get("ml_detected_skills", []),
    "projects": projects,
    "certifications": c_norm,
    "additional": {
        "community_service": data.get("community_service") or [],
        "raw_sections": {}
    },
    "ml_metadata": {
        "ml_detected_name": data.get("ml_detected_name"),
        "ml_clusters": data.get("ml_clusters", {})
    }
}

# also attach raw sections.json if exists
try:
    sections = json.load(open("sections.json", encoding="utf-8"))
    final["additional"]["raw_sections"] = sections
except:
    final["additional"]["raw_sections"] = {}

# write output
with open("output.json", "w", encoding="utf-8") as f:
    json.dump(final, f, indent=2, ensure_ascii=False)

print("Wrote output.json")
