import re
from unidecode import unidecode


def normalize_whitespace(text: str) -> str:
    # Replace carriage returns, collapse excessive whitespace
    text = text.replace('\r', ' ')
    text = re.sub(r'\n+', '\n', text)
    text = re.sub(r'[ \t]+', ' ', text)
    return text.strip()


def normalize_bullets(text: str) -> str:
    # Normalize all bullet types to a single dash
    bullet_chars = ["•", "◦", "▪", "‣", "·", "●", "●"]
    for b in bullet_chars:
        text = text.replace(b, "- ")
    return text


def remove_repeated_headers(text: str) -> str:
    lines = text.split("\n")
    cleaned = []
    seen = set()

    for line in lines:
        key = line.strip().lower()

        # Skip empty lines
        if not key:
            cleaned.append("")
            continue

        # Skip repeated lines (often header/footer artifacts)
        if key in seen:
            continue

        seen.add(key)
        cleaned.append(line)

    return "\n".join(cleaned)


def fix_broken_sentences(text: str) -> str:
    # Join lines that break mid sentence
    return re.sub(r'(?<![.!?])\n(?=[a-z])', ' ', text)


def clean_text(text: str) -> str:
    text = unidecode(text)
    text = normalize_bullets(text)
    text = normalize_whitespace(text)
    text = remove_repeated_headers(text)
    text = fix_broken_sentences(text)
    return text.strip()
