import json

# Assuming a file named 'data.json' exists
# Example content of 'data.json':
# {
#   "user": "Charlie",
#   "id": 12345
# }

try:
    with open('data.json', 'r') as file:
        data = json.load(file)
        print(f"User: {data['user']}, ID: {data['id']}")
except FileNotFoundError:
    print("Error: The file 'data.json' was not found.")
except json.JSONDecodeError as e:
    print(f"Error parsing JSON: {e}")

