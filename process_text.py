import os
import re

INPUT_DIR = "UserLibri/lm_data"
OUTPUT_FILE = "clean_text_data.txt"

def clean_text(text):
    text = text.lower()
    text = re.sub(r"[^a-z\s]", "", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text

with open(OUTPUT_FILE, "w", encoding="utf-8") as out:
    for file in os.listdir(INPUT_DIR):
        if file.endswith(".txt"):
            file_path = os.path.join(INPUT_DIR, file)
            print("Processing:", file)

            with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
                for line in f:
                    cleaned = clean_text(line)
                    if cleaned:
                        out.write(cleaned + "\n")

print("✅ Text preprocessing completed!")
print("Saved as:", OUTPUT_FILE)
