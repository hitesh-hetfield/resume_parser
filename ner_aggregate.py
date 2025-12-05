from transformers import pipeline
import os, collections
import json

# load cleaned text
txt = ""
for fname in ("cleaned_output.txt", "parsed_output.txt"):
    if os.path.exists(fname):
        txt = open(fname, encoding="utf-8").read()
        break
if not txt:
    print("No cleaned_output.txt or parsed_output.txt found.")
    raise SystemExit(1)

# use a larger window but avoid huge text
snippet = txt[:20000]  # first 20k chars

ner = pipeline("ner", model="dslim/bert-base-NER", aggregation_strategy="simple", device=-1)

ents = ner(snippet)

# aggregate
agg = {}
for e in ents:
    g = e['entity_group']
    w = e['word'].strip()
    s = float(e['score'])
    if g not in agg:
        agg[g] = {}
    if w not in agg[g]:
        agg[g][w] = {'count': 0, 'max_score': 0.0}
    agg[g][w]['count'] += 1
    agg[g][w]['max_score'] = max(agg[g][w]['max_score'], s)

# pretty print top items per group
for g in agg:
    items = sorted(agg[g].items(), key=lambda x: (-x[1]['count'], -x[1]['max_score']))
    print(f"\n=== {g} (top 20) ===")
    for w, v in items[:20]:
        print(f"{w}  count={v['count']}  max_score={v['max_score']:.3f}")

# save raw entities for inspection
open("ner_entities.json", "w", encoding="utf-8").write(json.dumps(ents, indent=2))
print("\nSaved ner_entities.json")
