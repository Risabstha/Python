
# if - else if - else

if 5 > 3 : 
    print("5 is greater than 3")
elif 5 < 3 :                    # else if - elif
    print("5 is less than 3")
else :
    print("5 is equal to 3")
    
    


# and, or , not - logical operators
x = 8
y = 12

if x > 5 and y > 10:
    print("Both conditions are true")

if x > 10 or y > 10:
    print("At least one condition is true")

if not x > 10:
    print("x is not greater than 10")
    
    
if x == 5 :         # equality operator
    print("x is  equal to 5")

if x != 5 :         # not equal operator
    print("x is not equal to 5")
    
    
# assignment,
# n = int(input("Enter a number: "))
n = 15
if (x := n) > 10:
    print(f"{x} is greater than 10")
    
    
    
# ternary operator 
# <value_if_true> if <condition> else <value_if_false>   

print("x is even") if x%2 == 0 else print("x is odd" )
