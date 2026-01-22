from collections import deque
from pathlib import Path

#Functia tail, n -> ultimele n linii care vor fi afisate

# functie deschide path -> incarca in memorie -> descarca automat deque pentru poate sa tina in memorie numai maxlength = n iteme de lista

def tail(path , n):

    with Path(path).open("r" , encoding="utf-8") as f:

        return list(deque(f, maxlen =n))
    
p = Path("problema5.txt")

p.write_text("Lorem 1\nLorem 2\nLorem 3\nLorem 4\nLorem 5\n")

ultimele_n_linii = tail(p,3)

print(ultimele_n_linii)

for n in ultimele_n_linii:
    print(n.strip())