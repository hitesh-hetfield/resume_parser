# run.py
import os, sys
import subprocess

if len(sys.argv) < 2:
    print("Usage: python run.py <resume_file>")
    sys.exit(1)

resume_file = sys.argv[1]

# Step order:
# 1. parse -> parser.py/test_parser.py writes parsed_output.txt
# 2. clean -> cleaner.py/test_cleaner.py writes cleaned_output.txt
# 3. split -> save_sections.py writes sections.json
# 4. postprocess -> simple_postprocess.py writes final_struct.json
# 5. name extraction -> extract_name.py writes final_struct_with_name.json
# 6. embed bullets -> embed_bullets.py writes bullets_embeddings.npy and bullets_texts.json
# 7. cluster -> cluster_bullets.py writes bullets_clusters.json
# 8. integrate clusters -> integrate_clusters.py writes final_struct_with_clusters.json
# 9. ml skill extraction -> extract_skills_semantic.py writes final_struct_with_skills.json
# 10. assemble -> assemble_final_output.py writes output.json

commands = [
    f"python test_parser.py \"{resume_file}\"",
    f"python test_cleaner.py \"{resume_file}\"",
    f"python save_sections.py \"{resume_file}\"",
    "python postprocess.py",
    "python extract_name.py",
    "python embed_bullets.py",
    "python cluster_bullets.py",
    "python integrate_clusters.py",
    "python extract_skills_semantic.py",
    "python assemble_final_output.py"
]

for cmd in commands:
    print('RUNNING →', cmd)
    rc = os.system(cmd)
    if rc != 0:
        print(f"Command failed: {cmd} (exit {rc}). You may inspect logs and re-run from that point.")
        break

print("If all commands succeeded, final output is in output.json")
