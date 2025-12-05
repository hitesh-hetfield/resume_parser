# simple_postprocess.py
import json, re
from collections import OrderedDict

def extract_emails(text):
    return re.findall(r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}', text)

def extract_phones(text):
    phones = re.findall(r'(\+?\d[\d\-\s\(\)]{7,}\d)', text)
    clean = [re.sub(r'[^\d+]', '', p) for p in phones]
    return list(dict.fromkeys(clean))

def bullets_to_list(text):
    items=[]
    for line in text.splitlines():
        line=line.strip()
        if not line: continue
        if line.startswith(('-', '*')):
            items.append(line.lstrip('-* ').strip())
        else:
            # comma split fallback for compact lines
            parts=[p.strip() for p in line.split(',') if p.strip()]
            if len(parts)>1:
                items.extend(parts)
            else:
                items.append(line)
    return items

def parse_experience(text):
    jobs=[]
    lines=[l for l in text.splitlines() if l.strip()]
    i=0
    while i < len(lines):
        header = lines[i]
        # header heuristic: "Company | Title Date"
        if '|' in header:
            comp, right = [p.strip() for p in header.split('|',1)]
            # attempt to split title from date by searching for year-like token
            m = re.search(r'(.+?)\s+([A-Za-z]{3}\s*\d{2,4}\s*[-–]\s*[A-Za-z]{3}\s*\d{2,4}|Present|present)$', right)
            if m:
                title = m.group(1).strip()
            else:
                title = right
            company = comp
        else:
            # fallback: treat whole header as company/title
            company = header
            title = ""
        # collect bullets
        bullets=[]
        j=i+1
        while j < len(lines) and not '|' in lines[j]:
            if lines[j].strip().startswith(('-', '*')):
                bullets.append(lines[j].lstrip('-* ').strip())
            else:
                if bullets:
                    bullets[-1] += ' ' + lines[j].strip()
                else:
                    bullets.append(lines[j].strip())
            j+=1
        jobs.append({'company': company, 'title': title, 'bullets': bullets})
        i = j
    return jobs

if __name__ == "__main__":
    sec = json.load(open("sections.json", encoding="utf-8"))
    whole = "\n".join(sec.values())
    out = OrderedDict()
    out['emails'] = extract_emails(whole)
    out['phones'] = extract_phones(whole)
    out['skills'] = bullets_to_list(sec.get('skills',''))
    out['certifications'] = bullets_to_list(sec.get('certifications',''))
    out['education'] = bullets_to_list(sec.get('education',''))
    out['projects'] = bullets_to_list(sec.get('projects',''))
    out['experience'] = parse_experience(sec.get('experience',''))
    with open("final_struct.json","w",encoding="utf-8") as f:
        json.dump(out, f, indent=2, ensure_ascii=False)
    print("Wrote final_struct.json")
