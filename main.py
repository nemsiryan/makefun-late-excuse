"""Write and print a one-line late excuse."""

from pathlib import Path

text = "Sorry I'm late — my neighbor's cat sat on my car keys, and moving her felt like evicting a tiny landlord who knows where I live."

try:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(text, encoding="utf-8")
except OSError:
    Path("entry.txt").write_text(text, encoding="utf-8")

print(text)
