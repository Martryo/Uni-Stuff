from pathlib import Path

p = Path.cwd()
min_size = 1024 * 1024 



for file in p.rglob("*.txt"):
    if file.stat().st_size > 1024:
        with open("raport.txt",  "w", encoding="utf-8") as f:
            f.write(file)