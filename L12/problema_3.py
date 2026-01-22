
 
import json
import csv
from pathlib import Path

#Paths
csv_p = Path("shoppingList.csv")
json_p = Path("shoppingList.json")

#Datale pe care vreau sa le adaug -> lista de liste
data = [
    ["Item","Quantity","Price"], #Heading
    ["Mere","20","8"], #Row1
    ["Pere","13","15"] #Row2
]

#Creez fisier, nu folosesc f.write() pentru ca ar trebuii sa ma ocup manual de virgule, sa dau typecast etc..
with csv_p.open("w", encoding="utf-8", newline='') as f:
    writer = csv.writer(f)

    writer.writerows(data)

#Partea cu conversia csv -> JSON



with csv_p.open("r", encoding="utf-8") as f:
    reader = csv.DictReader(f) # csv.reader citeste linii ca pe liste, csv.DictReader citeste linii ca pe dictionare si foloseste header ca pe keys

    #Folosesc data si list constructor ca sa fac o lista de dictionare
    data = list(reader) #Overwrite lista data pentru ca nu mai am nevoie de ea


#Save data , f -> file pointer , indet = 4 default ca sa poata sa fie citit mai usor
with json_p.open("w", encoding="utf-8")as f:

    json.dump(data, f , indent=4)  



