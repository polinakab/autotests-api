import json
json_data='{"name": "Иван", "age": 30,"is_student": false}'
parsed_data=json.loads(json_data)
print(parsed_data)


person = {
    "name": "Serge",
    "age": 30,
    "is_student": True
}

json_string=json.dumps(person, indent=4)
print(json_string)

with open ("json_example.json", "r", encoding="utf-8") as file:
    data=json.load(file)

with open("person.json", "w", encoding="utf-8") as file:
    json.dump(person, file, indent=4)