import json

talabalar=[
    {"ism": "Ali",   "baho": 90},
    {"ism": "Vali",  "baho": 78},
    {"ism": "Zara",  "baho": 95},
    {"ism": "Kamol", "baho": 82},
    {"ism": "Bek",   "baho": 91}
]
file_name = "talabalar.json"

with open (file_name,'w')as f:
    json.dump(talabalar,f,indent=4)
print("saqlandi")

