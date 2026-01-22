
from datetime import date , datetime ,timedelta
from pathlib import Path

p = Path("timp.txt")

if p.exists():
    with p.open("a" , encoding="utf-8") as f:
        f.write(str(datetime.now()))
elif not p.exists():
    with p.open("w" , encoding="utf-8") as f:
        f.write(str(datetime.now()))