import json
mahsulot=[]
def kirtish():
   while True:
        nomi=input("Mahsulot nomni kiriting: ")
        if nomi=="":
           break
        narx=float(input("Mahsulot narxini kiriting: "))
        if narx=="":
           break
        mah={
           "nomi":nomi,
           "narxi":narx
       }
        mahsulot.append(mah)
kirtish()
file_name="mahsulotlar.json"
with open(file_name,'w') as f:
    json.dump(mahsulot,f,indent=4)
print("Mahsulotlar saqandi!")
