# json.py

import json

# Словарь
data = {
    "name": "Nurka",
    "age": 17,
    "city": "Almaty"
}

# В JSON-строку
json_string = json.dumps(data, indent=4)
print("JSON format:")
print(json_string)

# Обратно в словарь
parsed = json.loads(json_string)
print("City:", parsed["city"])