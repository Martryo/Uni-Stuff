from pathlib import Path
import shutil


#Paths

working_dir = Path.cwd()
moving_dir = working_dir / "Txt_Dir" #Operatorul de impartire / reprezinta -> Join path folosit pe path objects din pathlib
moving_dir.mkdir(exist_ok=True) # exist_ok = True din caz ca exista folderu sa nu faca poc

#Codul de jos daca nu vreau sa le redenumesc

#for file in working_dir.glob("*.txt"):
    #shutil.copy(file , moving_dir)

#Daca doresc rename
for index , file in enumerate(working_dir.glob("*.txt"), start=1): #start =1 pentru ca nu vreau ca log sa inceapa de la 0
    file_name = f"log_{index}.txt"
    shutil.copy(file, moving_dir / file_name)
