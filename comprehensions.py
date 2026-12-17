odd_squares = [num ** 2 for num in range(1, 10) if num % 2 == 1]

print(odd_squares)
print(sum(odd_squares))
print(max(odd_squares))
print(min(odd_squares))

# OUTPUT:
# [1, 9, 25, 49, 81]
# 165
# 81
# 1
