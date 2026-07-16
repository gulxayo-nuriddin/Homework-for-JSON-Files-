import json 

file_name="talabalari.json"
with open(file_name,"r")as f:
    user=json.load(f)
    print(user)