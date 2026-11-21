"""
    Loops in Python
        1. for loop
        2. while loop
        3. Nested (for) loop
        4. Loop Control Statements (break, continue, pass) - same for nested loops
        5. loop else statement  - runs when the loop is exhausted or finished without a break statement
        6. Nested loop else statement
        7. enumerate() function - itterates over items and also provides the index of the item in the iterable object (list, tuple, string, etc.) - returns a tuple containing the index and the item
"""

#? for loop

print("Loop start :")
for i in range(5):
    print(i)
else:
    print("Loop else triggered")        #* loop else statement is executed when the loop is exhausted (no more items to iterate over) and not terminated by a break statement

print("-----------------------------------")



#? while loop - if we want to comparision operators (<, >, <=, >=, ==, !=) then we can use while loop : not applicable on for loop

i = 0
j = 0

print("While loop start :")
while i < 1:
    while j < 5:
        print("^" * (j+1))
        j += 1
    i += 1
else:
    print("While loop else triggered!")
    
print("-----------------------------------")



#? nested for loop

print("Nested loop start :")
for i in range(1):
    for j in  range(4):
        print("*" * (j+1))
    
print("-----------------------------------")



#? Loop Control Statements (break, continue, pass) - cannot be used in while loop, only in for loop and cannot be used with ternary operator, match case statement, logical operators, membership operators, identity operators, nested if-else statement

print("Loop Control Statements start :")
for i in range(5):
    if i == 2:
        continue        #* continue statement is used to skip the current iteration of the loop and move to the next iteration
    elif i == 3:
        pass            #* pass statement is used to do nothing, It acts as a placeholder when Python requires a statement, but you don't want to execute anything yet.
    elif i == 4:
        break           #* break statement is used to exit the loop when a certain condition is met
    print(i)
    
    
print("-----------------------------------")


#? enumerate() function - itterates over items and also provides the index of the item in the iterable object (list, tuple, string, etc.) - returns a tuple containing the index and the item

print("Enumerate function start :")
fruits = ["apple", "banana", "cherry", "avocardo"]
for fruit in enumerate(fruits):
    print(fruit)