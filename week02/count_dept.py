import json

with open("contacts.json", "r", encoding="utf-8") as f:
    data = json.load(f)

res = {}
for p in data:
    dept = p["department"]
    if dept in res:
        res[dept] = res[dept] + 1
    else:
        res[dept] = 1

for dept in res:
    print(dept, res[dept])
