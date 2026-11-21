"""
    Basic IO operation
    1. print()
    2. input()
       2.1 numeric input - int(input("Enter a number: "))
       2.2 float input - float(input("Enter a number: "))
    3. Formatting output
        3.1 f-string - print(f"Hello {name}")
        3.2 using commas - print("Hello", name)
    4. Taking multiple inputs
"""

#? print() function
print("Hello World")

print("---------------------------------")


#? input() function
name  = input("Enter your name: ")
print(f"Hello {name}")                      #* formatted output using f-string

number = int(input("Enter a number: "))
print(f"You entered: {number}")

float = float(input("Enter a float number: "))
print(f"You entered: {float}")

print("---------------------------------")



#? Taking multiple inputs
a, b, c = input("Enter three numbers separated by space: ").split()         #* split() by default splits a string using whitespace
print(f"You entered: {a}, {b}, {c}")