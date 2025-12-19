import json

# JSON data as a Python string (note the double quotes within the string)
json_string = '{"name": "Alice", "age": 30, "skills": ["Python", "JSON"]}'

# Parse the JSON string into a Python dictionary
data = json.loads(json_string)

# Access the data using standard Python dictionary/list syntax
print(f"Name: {data['name']}")
print(f"Age: {data['age']}")
print(f"Skill 1: {data['skills'][0]}")
