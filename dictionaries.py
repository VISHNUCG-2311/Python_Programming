student = {"name": "Arun", "age": 22}

student["city"] = "Chennai"
student["name"] = "Kumar"
del student["age"]

print(student, len(student))
print("name" in student, "Kumar" in student)

# OUTPUT:
# {'name': 'Kumar', 'city': 'Chennai'} 2
# True False
