from pathlib import Path

LINE = "You and I both know 6:30 was a fantasy we invented last night; let's renegotiate like adults at 7:15."

out_dir = Path("/output")
out_dir.mkdir(parents=True, exist_ok=True)
(out_dir / "entry.txt").write_text(LINE.strip(), encoding="utf-8")
