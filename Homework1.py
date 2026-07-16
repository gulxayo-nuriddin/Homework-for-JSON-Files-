import json
talaba ={
    "ism":"Ali",
    "yosh":20,
    "baho":88
}

file_name = "talaba.json"

with open (file_name,'w')as f:
    json.dump(talaba,f)
print("saqlandi")
