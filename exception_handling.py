try:
    num1 = int("hello")
    print(num1)

except ValueError:
    print("Invalid input")

finally:
    print("Program completed")

# OUTPUT:
# Invalid input
# Program completed
