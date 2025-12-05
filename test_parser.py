from parser import extract_text
import sys

if len(sys.argv) < 2:
    print("Usage: python test_parser.py <resume_file>")
    sys.exit(1)

resume_path = sys.argv[1]

text = extract_text(resume_path)

print("\n------ EXTRACTED TEXT (First 500 chars) ------\n")
print(text[:500])

with open("parsed_output.txt", "w", encoding="utf-8") as f:
    f.write(text)

print("\nFull parsed text saved to parsed_output.txt\n")
