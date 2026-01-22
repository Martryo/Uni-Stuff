#Problema 1) Creeaza un fisier note.txt si scrie 3 linii. Apoi citeste-l linie cu linie si numeroteaza liniile afisate
    

from pathlib import Path


p = Path("testing1.txt")
with p.open("w", encoding="utf-8") as f:
    f.write("Lorem ipsum Dolores\n")
    f.write("New York, Spain, Kuweit\n")
    f.write("Hakuna Matata\n")
 
with p.open("r", encoding="utf-8") as f:
    for index,line in enumerate(f):
        print(index+1,line, end="")

#enumerate functie care imi permite sa accesez si indexul si itemu din lista / randu | end = "" ca sa nu am 2 new lines la final de print