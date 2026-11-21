
"""
    Decorators:
        A decorator is a function that adds extra behavior to another function without changing that function's original code.
        
"""


#? decorator function
def my_decorator(func):
    def wrapper():
        print("Before the function runs")

        func()

        print("After the function runs")

    return wrapper


@my_decorator           #* decorator syntax
def say_hello():
    print("Hello!")


say_hello()

print("-----------------------------")


#? Decorators with arguments

def my_decorator(func):
    def wrapper(*args, **kwargs):                   #* It is syntax, Accepts any number of positional and keyword arguments 
        print("Function is starting")

        result = func(*args, **kwargs)

        print("Function has finished")
        return result                             #* since func is returned at last it will print after "Function has finished"

    return wrapper


@my_decorator
def add(a, b):
    return a + b


print("==")

result = add(10, 20)
print(result)

print("-----------------------------")


#? Decorators that measure execution time
import time
from functools import wraps

def timer(func):
    @wraps(func)                                #* @wraps in Python preserves the original function's metadata when you decorate it with another function.
    def wrapper(*args, **kwargs):
        start = time.perf_counter()

        result = func(*args, **kwargs)

        end = time.perf_counter()
        print(f"Execution time: {end - start:.4f} seconds")

        return result

    return wrapper


@timer
def calculate():
    """ this is doc string for calculate function which calculate.__docs__ will return / print"""
    time.sleep(1)
    print("Calculation complete")


calculate()
print(calculate.__name__)               #* since we used @wraps, the original function's name is preserved, if @wraps is not used, the name would be 'wrapper'
print(calculate.__doc__)