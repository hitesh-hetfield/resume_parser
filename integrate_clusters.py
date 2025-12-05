import json

# load clusters
clusters_data = json.load(open("bullets_clusters.json", encoding="utf-8"))

clusters = clusters_data.get("clusters", {})

cluster0 = clusters.get("0") or clusters.get(0) or []
cluster1 = clusters.get("1") or clusters.get(1) or []

result = {
    "job_headers": cluster0,
    "experience_bullets_semantic": cluster1
}

# load final_struct.json or final_struct_fixed.json
try:
    base = json.load(open("final_struct_fixed.json", encoding="utf-8"))
except:
    base = json.load(open("final_struct.json", encoding="utf-8"))

base["ml_clusters"] = result

json.dump(base, open("final_struct_with_clusters.json", "w", encoding="utf-8"), indent=2, ensure_ascii=False)
print("Wrote final_struct_with_clusters.json")
