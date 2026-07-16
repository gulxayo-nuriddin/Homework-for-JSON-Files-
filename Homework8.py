import json

file_name ="kontaktlar.json"
shahar = input("Shahar nomini kiriting:").strip().lower()

topdim=0
with open (file_name,'r')as f:
    raqamlar = json.load(f)
for kontakt in raqamlar:
    if kontakt["shahar"].lower()==shahar:
        print(f"{kontakt["ism"]} {kontakt["telefon"]}")
        topdim=1
    
if not topdim:
    print("bunday kontakt yoq")