import json

file_name = "mahsulotlari.json"

with open(file_name, 'r', encoding='utf-8') as f:
    mahsulotlar = json.load(f)
eng_qimmat = mahsulotlar[0]
eng_arzon = mahsulotlar[0]

for mahsulot in mahsulotlar:
    if mahsulot['narx'] > eng_qimmat['narx']:
        eng_qimmat = mahsulot
    if mahsulot['narx'] < eng_arzon['narx']:
        eng_arzon = mahsulot

print(f"Eng qimmat: {eng_qimmat['nomi']} — {eng_qimmat['narx']} so'm")
print(f"Eng arzon:  {eng_arzon['nomi']} — {eng_arzon['narx']} so'm")
