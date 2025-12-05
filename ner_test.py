from transformers import pipeline
import os

# load cleaned text
txt = ""
for fname in ("cleaned_output.txt", "parsed_output.txt"):
    if os.path.exists(fname):
        txt = open(fname, encoding="utf-8").read()
        break
if not txt:
    print("No cleaned_output.txt or parsed_output.txt found.")
    raise SystemExit(1)

# small snippet (avoid huge text for quick run)
snippet = txt[:4000]  # first 4k chars

# create NER pipeline (uses a light model)
ner = pipeline("ner", model="dslim/bert-base-NER", aggregation_strategy="simple")

entities = ner(snippet)
print("Entities found (first snippet):")
for ent in entities:
    print(ent)
