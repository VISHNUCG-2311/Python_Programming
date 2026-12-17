file_name = "sample.txt"

with open(file_name, "w") as file:
    file.write("Welcome to Python Programming")

with open(file_name, "r") as file:
    content = file.read()

print(content)

# OUTPUT:
# Welcome to Python Programming
