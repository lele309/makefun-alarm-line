import os

TEXT = "You and I both know 6:30 was a fantasy we invented last night; let's renegotiate like adults at 7:15."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT.strip())
