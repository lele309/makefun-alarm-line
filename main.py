from pathlib import Path

dawn_plea = "I set you for 6:30 like a person with a future; kindly pretend you never met that optimist and wake me at 7:15."
dawn_target = Path("/output/entry.txt")
dawn_target.parent.mkdir(parents=True, exist_ok=True)
dawn_target.write_text(dawn_plea.strip(), encoding="utf-8")
