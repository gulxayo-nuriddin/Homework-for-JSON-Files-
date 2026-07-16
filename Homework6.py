import json 

file_name="talabalari.json"
with open (file_name,'r')as f:
    talabalar=json.load(f)
for talaba in talabalar:
     if talaba["baho"] >=85:
          print(talaba["ism"])