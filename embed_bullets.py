import json
from sentence_transformers import SentenceTransformer
import numpy as np
import os, csv

# load sections -> experience bullets
sec_file = "sections.json"
if not os.path.exists(sec_file):
    raise SystemExit("sections.json not found. Run save_sections.py first.")

sections = json.load(open(sec_file, encoding="utf-8"))
exp_text = sections.get("experience","")
# split into lines and keep only bullet-like lines
lines = [l.strip() for l in exp_text.splitlines() if l.strip()]
bullets = []
for l in lines:
    if l.startswith(("-", "*")):
        bullets.append(l.lstrip("-* ").strip())
    else:
        # also accept lines that look like sentences with verbs
        if len(l.split()) > 6:
            bullets.append(l)

if not bullets:
    print("No bullets found in experience section. Bullets len=0")
    raise SystemExit(0)

print(f"Found {len(bullets)} bullets. Loading model...")

model = SentenceTransformer("all-MiniLM-L6-v2")  # light and fast
embeddings = model.encode(bullets, show_progress_bar=True, convert_to_numpy=True, normalize_embeddings=True)

# write a csv with bullet and vector norm (quick sanity)
out_csv = "bullets_embeddings.csv"
with open(out_csv, "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(["bullet","vec_norm"])
    for b, v in zip(bullets, embeddings):
        w.writerow([b, float(np.linalg.norm(v))])

print(f"Wrote {out_csv} with {len(bullets)} rows.")
# also save embeddings npy and bullets
import numpy as np
np.save("bullets_embeddings.npy", embeddings)
json.dump(bullets, open("bullets_texts.json","w",encoding="utf-8"), indent=2, ensure_ascii=False)
print("Saved bullets_texts.json and bullets_embeddings.npy")
