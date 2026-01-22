from pathlib import Path



#Setez Path
p = Path("testing2.txt")

#Creez
numere = [0,1,32,47,7,20,64,7,80,9]


#Creez fisier + scriu in el
with p.open("w", encoding="utf-8") as f:
    for n in numere:
        f.write(str(n) + "\n")


#counter
count = 0

#Citesc din el , iau fiecare linie ii dau clean, si typecast in int ca sa mearga adunarea
with p.open("r", encoding="utf-8") as f:
    for line in f:
        clean = int(line.strip())
        count += clean

#Print rezultat
print(count)


