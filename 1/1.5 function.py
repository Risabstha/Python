
# Built in functions :
print("Hello")
len([1, 2, 3])
type(10)



# User defined functions : ( can use default parameters as well)
def function_name(parameters = "default value"):
    return parameters

print(function_name("This is the parameter passed to the function"))

    
    
# lambda (nameless) functions : Anonymous Functions, one line functions, used for short and simple functions, often used with HOFs
# saame as => def square(x):
#                 return x**2
square = lambda x: x**2             # lambda arguments : expression
print(square(5))                    # print( (lambda x: x**2)(5) ) 



# HOF (Higher Order Functions) : functions that can take other functions as arguments or return functions as output
def abs(x):
    if x < 0:
        return -x
    else:
        return x
def apply(func, value):             # HOF
    return func(value)
print("absolute value of -5 is " + str(apply(abs, -5)))



#  Multiple Positional Argument  - for tuples
def add_all(*numbers):          # takes all arguments as a tuple
    sum = 0
    for val in numbers:
        sum += val
    print("sum of all numbers is " + str(sum))

add_all(1,2,3)



# Multiple Keyword Arguments - for dictionaries, key value pairs
def show_info(**data):
    print(data["name"])

show_info(name="Alex", age=16)
