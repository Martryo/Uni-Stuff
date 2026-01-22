from pathlib import Path

p = Path("timp.txt")
print(p.stat().st_size)
