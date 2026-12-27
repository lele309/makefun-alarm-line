from pathlib import Path

line = "Six snoozes. I am not your alarm anymore, I am your accomplice."
Path("/output").mkdir(parents=True, exist_ok=True)
Path("/output/entry.txt").write_text(line.strip() + "\n")
