
"""
    Conditions in Python
        1. if-else / Nested if-else Statement
        2. Match case (Switch Statement) 
        3. Ternary Operator
        4. in , not in  (Membership Operators)
        5. is , is not  (Identity Operators)
        6. Logical Operators ( and, or, not )
"""
 
#? if-else Statement

how_was_the_day = "good"

if how_was_the_day == "good":               #* = for assignment, == for comparison
    print("Today is a good day")
elif how_was_the_day == "average":
    print("Today is an average day")
elif how_was_the_day == "bad":
    print("Today is a bad day")
else:
    print("No information about that day")
    
    
print("-----------------------------------")



#? Nested if-else Statement

order = "pizza"
if how_was_the_day == "good":
    if order == "pizza":            
        print("You ordered pizza on a good day")
        

print("-----------------------------------")



#? Ternary Operator

age_18_plus = True
print("Your are eligible to vole" if age_18_plus else "You are not eligible to vote")      #* ternary operator in python


print("-----------------------------------")



#? Match case (Switch Statement)

match how_was_the_day:
    case "good":
        print("Today is a good day")
        break;    
    case "average":
        print("Today is an average day")
        break;
    case "bad":
        print("Today is a bad day")
        break;
    case _:                                 # way to express default case in match case statement
        print("No information about that day")


print("-----------------------------------")



#? Logical Operators ( and, or, not )

if age_18_plus and how_was_the_day == "good":
    print("You are eligible to vote and today is a good day")
elif age_18_plus or how_was_the_day == "good":
    print("You are eligible to vote or today is a good day")
elif not age_18_plus:
    print("You are not eligible to vote")


print("-----------------------------------")




#? Membership Operators
#! checks whether a value is present in a sequence or not

x = ["javascript", "python", "java", "c++"]
print("is python in x:", "python" in x)          
print("is rust not in x:", "rust" not in x)


print("-----------------------------------")



#? Identity Operators
#! checks wheather 2 refrences point to the same object in memory or not

a = [1, 2, 3]
b = a
c = [1, 2, 3]

print("is a is b:", a is b)             #* True because both a and b point to the same object
print("is a is c:", a is c)             #* False because a and c
print("is a is not c:", a is not c)      #* True because a and c point to different objects