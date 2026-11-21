"""
    Function
        1. Built-in functions
        2. User-defined functions
            2.1 Types based on parameters and return values  
                 2.1.1 No parameter
                 2.1.2 Parameters
                 2.1.3 Multiple Positional Argument 
                 2.1.4 Multiple Keyword Arguments
        3. Lambda functions (Anonymous functions)
        4. Recursive functions
        5. Generator functions  - Function that produces values one at a time
        6. Higher-order functions (HOF) - Accept or return other functions, like map(), filter()
        7. Async functions
"""

#? Built-in functions
#! These are functions that Python already provides. You can use them without defining them yourself.

print("Hello, World!")          #* print() is a built-in function that outputs text to the console
print(len("Hello, World!"))    #* len() is a built-in function that returns the length of a string
print(type(42))                #* type() is a built-in function that returns the type of an object
print(max(1, 2, 3))              #* max() is a built-in function that returns the maximum value from the given arguments
print(sum([1, 2, 3, 4, 5]))        #* sum() is a built-in function that returns the sum of all items in an iterable

print("-----------------------------------")



#? User-defined functions
#! These are functions you create yourself using the def keyword.

#! parameter
def greeting(name):
    return f"Hello, {name}!"            #* f - formatted string literal ( pythons template string ) - allows you to embed expressions inside string literals using curly braces {}

print(greeting("Lionel"))


#! no parameter
def say_hello():
    print("Hello, World!")

say_hello()
 

#! multiple positional arguments
def add_numbers(*args):          #* *args allows you to pass a variable number of positional arguments to the function
    return sum(args)
print("sum : ",add_numbers(1,2,3,4,5,6,7,8,9,10))


#! multiple keyword arguments
def show_info(**kwargs):         #* **kwargs allows you to pass a variable number of keyword arguments to the function
    for key, value in kwargs.items():
        print(f"{key}: {value}")
    
show_info(name="lionel", age=39)


print("-----------------------------------")



#? Lambda functions (Anonymous functions)
#! A lambda function is a small, anonymous function defined with the lambda keyword. It contains a single expression.

add = lambda x, y : x + y                   #* lambda = keyword to create lambda functions
                                            #* x,y = parameters
                                            #* x+y = expression to evaluate and return
print("sum using lambda : ",add(1,2))

print("-----------------------------------")



#? Recursive functions
#! A recursive function calls itself to solve a problem in smaller steps.

def factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n-1)

print(factorial(5))             #* Output: 120

print("-----------------------------------")



#? Generator functions
#! A generator function uses yield to produce values one at a time instead of returning them all at once.

def demo():
    yield 5
    yield 10
    yield 15
gen = demo()
print("Generator function output : ")
print(next(gen))          #* Output: 5
print(next(gen))          #* Output: 10
print(next(gen))          #* Output: 15

print("-----------------------------------")



#? Higher-order functions (HOF)
#! a function that takes another function as an argument or returns a function as a result.

def abs(x):
    if x < 0:
        return -x               #* Return the absolute value of x
    else:   
        return x
    
def convert_to_absolute(func, value):            #* HOF - taking function as input and returning function output
    return func(value)

print("absolute value of -5 is " + str(convert_to_absolute(abs, -5)))

print("-----------------------------------")



#? Async functions
#! It is used mostly for database operations, network request, I/O bound tasks, api calls, etc

async def fetch_data():
    print("Fetching data...")
    await asyncio.sleep(2)  # Simulate a network request with a delay
    print("Data fetched!")
print( fetch_data())