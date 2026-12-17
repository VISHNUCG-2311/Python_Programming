fruits = ["mango", "fig", "banana", "kiwi"]

print(sorted(fruits, key=len))
print(sorted(fruits, key=len, reverse=True))

numbers = [10, 20, 30]
numbers.append(40)
print(numbers)

numbers.remove(20)
print(numbers)

# OUTPUT:
# ['fig', 'kiwi', 'mango', 'banana']
# ['banana', 'mango', 'kiwi', 'fig']
# [10, 20, 30, 40]
# [10, 30, 40]
