from transformers import pipeline
import os, json

# load cleaned text
txt = ""
for fname in ("cleaned_output.txt", "parsed_output.txt"):
    if os.path.exists(fname):
        txt = open(fname, encoding="utf-8").read()
        break

if not txt:
    raise SystemExit("No cleaned_output.txt found.")

# split into lines
lines = [l.strip() for l in txt.splitlines() if l.strip()]

# we only consider lines with 1–4 words as “name candidates”
candidates = [l for l in lines if 1 <= len(l.split()) <= 4]

if not candidates:
    raise SystemExit("No name candidates found.")

ner = pipeline("ner", model="dslim/bert-base-NER", aggregation_strategy="simple")

scores = []
for c in candidates:
    ents = ner(c)
    person_score = sum(e['score'] for e in ents if e['entity_group'] == "PER")
    scores.append((c, person_score))

# choose the line with highest person_score
best = max(scores, key=lambda x: x[1])[0]

print("Candidate name detected:", best)

# merge into final struct
try:
    base = json.load(open("final_struct_with_clusters.json", encoding="utf-8"))
except:
    base = {}

base["ml_detected_name"] = best

json.dump(base, open("final_struct_with_name.json", "w", encoding="utf-8"), indent=2, ensure_ascii=False)
print("Wrote final_struct_with_name.json")
