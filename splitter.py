# splitter.py
import re
from collections import OrderedDict

# Common headings to detect (ordered by priority)
SECTION_HEADERS = [
    "contact", "summary", "profile", "objective",
    "experience", "work experience", "professional experience",
    "employment history", "projects", "publications",
    "education", "certifications", "skills", "technical skills",
    "achievements", "awards", "positions", "interests"
]

# Compile regex for headings (word boundary, case-insensitive)
HEAD_RE = re.compile(r'^\s*(?:' + r'|'.join([re.escape(h) for h in SECTION_HEADERS]) + r')\s*[:\-]?\s*$',
                     flags=re.IGNORECASE)


def find_headings(lines):
    """
    Return list of tuples (index, heading_text) for lines that look like section headings.
    """
    hits = []
    for i, line in enumerate(lines):
        s = line.strip()
        # exact match of header word(s)
        if HEAD_RE.match(s):
            hits.append((i, s))
            continue
        # other heuristics: lines in ALL CAPS with length < 40 and few words
        if s.isupper() and 1 <= len(s.split()) <= 4 and len(s) < 40:
            hits.append((i, s))
            continue
        # lines that are a single word like "Experience" or "Skills"
        if re.match(r'^[A-Za-z ]{3,30}$', s) and s.lower() in " ".join(SECTION_HEADERS):
            hits.append((i, s))
    return hits


def split_into_sections(text):
    """
    Split cleaned resume text into sections using heading detection heuristics.
    Returns OrderedDict {section_name: content}
    """
    lines = text.splitlines()
    headings = find_headings(lines)

    # If no headings found: fallback - try to split by common keywords inside text
    if not headings:
        combined = "\n".join(lines)
        sections = OrderedDict()
        for h in ["experience", "skills", "education", "projects"]:
            m = re.search(r'\b' + h + r'\b', combined, flags=re.IGNORECASE)
            if m:
                # crude split on keyword
                parts = re.split(r'(?i)\b' + h + r'\b', combined, maxsplit=1)
                sections[h] = parts[1].strip() if len(parts) > 1 else ""
                combined = parts[0]
        sections["remainder"] = combined.strip()
        return sections

    # Build sections by slicing between headings
    sections = OrderedDict()
    for idx, (line_idx, heading_text) in enumerate(headings):
        start = line_idx + 1
        end = headings[idx + 1][0] if idx + 1 < len(headings) else len(lines)
        key = heading_text.strip().lower().rstrip(':').replace(' ', '_')
        content = "\n".join([l for l in lines[start:end]]).strip()
        sections[key] = content

    # Post-process: normalize keys (map variations to standard names)
    key_map = {
        "work_experience": "experience",
        "professional_experience": "experience",
        "employment_history": "experience",
        "technical_skills": "skills",
        "certifications": "certifications",
        "projects": "projects",
        "education": "education",
        "summary": "summary",
        "profile": "summary",
        "objective": "summary",
        "skills": "skills",
        "contact": "contact",
    }
    normalized = OrderedDict()
    for k, v in sections.items():
        base = k.split()[0]
        mapped = key_map.get(k, None)
        if not mapped:
            # try to match by substring
            found = None
            for mk in key_map:
                if mk in k:
                    found = key_map[mk]
                    break
            mapped = found or k
        # merge if exists
        if mapped in normalized:
            normalized[mapped] += "\n" + v
        else:
            normalized[mapped] = v
    return normalized
