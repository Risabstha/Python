
"""
    Comprehensions
        comprehensions are a short and easy way to create new lists, sets, dictionaries, or generators from existing sequences using a single line of code.
        
        There are 4 main types of comprehensions in Python:
            1. List comprehension
            2. Set comprehension
            3. Dictionary comprehension
            4. Generator comprehension
"""

#? List Comprehension
#! List comprehension is used to create a new list in a single line.

#* Normal way to create a list:
numbers = [1, 2, 3, 4, 5]
squares = []

for n in numbers:
    squares.append(n * n)

print("Normal squares:", squares)

#* Using list comprehension:
squares = [n * n for n in numbers]   #* syntax: [expression for item in iterable]
print("Comprehension squares:", squares)

print("-----------------------------")



#? Set Comprehension
#! Set comprehension is used to create a new set in a single line.

#* list to set comprehension:
squares_set = {n * n for n in numbers}      #* syntax: {expression for item in iterable}
print("Comprehension squares set:", squares_set)

print("-----------------------------")



#? Dictionary Comprehension
#! Dictionary comprehension is used to create a new dictionary in a single line.


x = {n: n * n for n in numbers}      #* syntax: {key_expression: value_expression for item in iterable}
print("Comprehension squares dictionary:", x)

print("-----------------------------")



#? Generator Comprehension
#! Generator comprehension is used to create a new generator in a single line.

squares = (n * n for n in range(1, 6))


for value in squares:
    print(value)