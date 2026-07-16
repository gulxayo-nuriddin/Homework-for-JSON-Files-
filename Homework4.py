import json

talabalar=[
    {"ism": "Ali",   "telefon": "+998901234567", "shahar": "Toshkent"},
    {"ism": "Vali",  "telefon": "+998907654321", "shahar": "Samarqand"},
    {"ism": "Zara",  "telefon": "+998991112233", "shahar": "Toshkent"},
    {"ism": "Kamol", "telefon": "+998993334455", "shahar": "Buxoro"}
]
file_name="kontaktlar.json"

with open (file_name,'w')as f:
    json.dump(talabalar,f,indent=4)
print("saqlandi")