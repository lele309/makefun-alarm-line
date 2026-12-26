import os

TEXT = "Five more minutes and I'll become a person who exercises, answers emails, and forgives you for existing."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT.strip())
