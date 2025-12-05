import os, json, re
import numpy as np
from sentence_transformers import SentenceTransformer, util

# -------------------------
# 1. Skill vocabulary
# -------------------------
skill_vocab = [
    "python", "sql", "machine learning", "deep learning", "tensorflow",
    "pytorch", "scikit-learn", "xgboost", "data analysis", "feature engineering",
    "model evaluation", "docker", "fastapi", "rest api", "gcp",
    "numpy", "pandas", "matplotlib", "seaborn", "transformers", "nlp",
    "classification", "regression", "time series", "automation"
]

# -------------------------
# 2. Load cleaned resume text
# -------------------------
txt = ""
for fname in ("cleaned_output.txt", "parsed_output.txt"):
    if os.path.exists(fname):
        txt = open(fname, encoding="utf-8").read()
        break

# split text into sentences
sentences = re.split(r'[.\n]', txt)
sentences = [s.strip() for s in sentences if s.strip()]

# -------------------------
# 3. Load SentenceTransformer
# -------------------------
model = SentenceTransformer("all-MiniLM-L6-v2")

# embed skills + sentences
skill_emb = model.encode(skill_vocab, convert_to_tensor=True)
sent_emb = model.encode(sentences, convert_to_tensor=True)

# compute cosine similarity
sim_matrix = util.cos_sim(skill_emb, sent_emb)

# threshold for semantic match
threshold = 0.45

detected = []
for i, skill in enumerate(skill_vocab):
    row = sim_matrix[i]
    if float(row.max()) > threshold:
        detected.append(skill)

# dedupe detected skills
detected = sorted(list(set(detected)))

print("\nSemantic skills detected:", detected)

# merge into final JSON
try:
    base = json.load(open("final_struct_with_name.json", encoding="utf-8"))
except:
    base = {}

base["ml_detected_skills"] = detected

json.dump(base, open("final_struct_with_skills.json", "w", encoding="utf-8"), indent=2, ensure_ascii=False)
print("\nWrote final_struct_with_skills.json")
