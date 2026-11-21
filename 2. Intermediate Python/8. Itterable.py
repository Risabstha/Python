
"""
    Itterables in python
        - An iterable is any object you can go through one item at a time, usually using a for loop.
    
    Itterable vs itterator:
        - Iterable: an object you can get an iterator from.  (list, tuple, set, string, dictionary, etc)
        - Iterator: an object that supplies the next item each time you call next().
"""

#? Basic Iterables: Lists, Tuples, Sets, Strings, Dictionaries

number = [22,33,44,55,66]               #* list
x = (11,33,22,44)                       #* tuple
y = {1,2,3,4,5}                         #* set
z = "Hello"                             #* string
d = {"a": 1, "b": 2, "c": 3}            #* dictionary

print("Numbers:")
for num in number:
    print(num)
    

print("Lists:")
for value in enumerate(x):
    print(value)

print("Sets:")
for item in y:
    print(item)

print("Strings:")
for char in z:
    print(char)
    
print("Dictionaries:")
for key, value in d.items():
    print(key, value)
    
print("Range:")
for i in range(5):
    print(i)
    
    
print("-----------------------------")


#? Itterable vs itterator

numbers = [999, 222, 3333, 1, 555]      #* This is an iterable (list)

itterator = iter(numbers)               #* Get an iterator from the iterable

print(next(itterator))  # Output: 1
print(next(itterator))  # Output: 2
print(next(itterator))  # Output: 3
print(next(itterator))  # Output: 4
print(next(itterator))  # Output: 5

print("-----------------------------")


#? The connection to type annotations

from collections.abc import Iterable

def print_items(items: Iterable[int]) -> None:                  #* Iterable[int] means you can pass different types of objects that Python can loop through using a for loop (lists, tuples, sets, etc.) but integers only.
    for item in items:
        print(item)
        
print_items([1, 2, 3])
print("==")
print_items((4, 5, 6))
print("==")
print_items({7, 8, 9})
print("==")
print_items(range(3))