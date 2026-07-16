import json

file_name="talabalari.json"

with open(file_name,'r') as f:
    talabalar=json.load(f)
eng_katta=talabalar[0]
eng_kichkina=talabalar[0]
count=0
jami=0
for talaba in talabalar:
    if talaba["baho"]>eng_katta["baho"]:
        eng_katta=talaba
    elif talaba["baho"]<eng_kichkina["baho"]:
        eng_kichkina=talaba
    count+=1
    jami+=talaba["baho"]
print(f"eng kattasi {eng_katta["ism"]}-{eng_katta["baho"]}")
print(f"eng kichkinasi {eng_kichkina["ism"]}-{eng_kichkina["baho"]}")
print(f"o'rtachasi:-{jami/count}")