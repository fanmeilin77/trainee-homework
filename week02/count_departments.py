import json
with open("contacts.json", encoding="utf-8") as file:
    contacts = json.load(file)
counts = {}

for person in contacts:
    department = person["department"]
    if department not in counts:
        counts[department] = 0
    counts[department] += 1
for department, number in counts.items():
    print(f"{department}：{number}人")