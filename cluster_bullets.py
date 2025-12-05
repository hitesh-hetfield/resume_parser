import json, numpy as np
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score

# load bullets + embeddings
bullets = json.load(open("bullets_texts.json", encoding="utf-8"))
emb = np.load("bullets_embeddings.npy")

# try k=2..5 and pick best silhouette
best_k = 2
best_score = -1
scores = {}
for k in range(2, min(6, len(bullets))):
    km = KMeans(n_clusters=k, random_state=42, n_init=10)
    labels = km.fit_predict(emb)
    if len(set(labels)) > 1:
        s = silhouette_score(emb, labels)
    else:
        s = -1
    scores[k] = s
    if s > best_score:
        best_score = s
        best_k = k

print("Silhouette scores by k:", scores)
print("Best k =", best_k, "score=", best_score)

# final clustering
km = KMeans(n_clusters=best_k, random_state=42, n_init=10)
labels = km.fit_predict(emb)

# build cluster -> bullets map
clusters = {}
for lbl, b in zip(labels, bullets):
    clusters.setdefault(int(lbl), []).append(b)

# print cluster summary
for lbl in sorted(clusters.keys()):
    print(f"\n--- CLUSTER {lbl} (n={len(clusters[lbl])}) ---")
    for s in clusters[lbl][:6]:
        print("-", s)

# save to JSON
out = {"k": int(best_k), "scores": scores, "clusters": clusters}
json.dump(out, open("bullets_clusters.json", "w", encoding="utf-8"), indent=2, ensure_ascii=False)
print("\nSaved bullets_clusters.json")
