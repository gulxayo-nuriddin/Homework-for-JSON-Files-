import json

file_name1="a.json"
file_name2="b.json"

with open(file_name1,'r') as a:
    a=json.load(a)

with open(file_name2,'r') as b:
    b=json.load(b)

for  talaba in a:
    print(f"{talaba["ism"]}-{talaba["baho"]}")

for talaba in b:
    if not talaba["ism"] in [t["ism"] for t in a]:
        print(f"{talaba["ism"]}-{talaba["baho"]}")