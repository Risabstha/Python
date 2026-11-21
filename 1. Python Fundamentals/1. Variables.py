"""
    Python variables described by their scope and purpose
    1. Local Variable   - Defined inside a function or scope (if-else, etc)
    2. Global Variable  - Defined outside a function and accessible through the file/module
    3. Non-local Variable - Variable defined in outer function that inner function wants to access and modify
    4. Instance Variable - Belongs to particular instance of class  ( OOP's related)
    5. Class Variable - Shared by instance of a class   (OOP's related)
"""

#? Local Variable
def function1(param):
    localVariable = param               # * inner variable that only exists inside the function
    return localVariable * 2

print("local Variable : ",function1(5))
print("-----------------------------------------------")



#? Global Variable
globalVariable = 10                    # * outer variable that exists outside the function and can be accessed

def functin2(param):
    return globalVariable * param

def function3(param):
    global globalVariable              # * to modify the global variable inside the function, we need to declare it as global
    globalVariable = 20
    return globalVariable * param

print("Global Variable (before): ", globalVariable)
print(functin2(5))
print("Global Variable (after): ", globalVariable)
print(function3(5))
print("-----------------------------------------------")



#? Non-local Variable

def outer_function():
    outerVariable = 10
    def inner_function():
        nonlocal outerVariable         # * to modify the outer variable inside the inner function, we need to declare it as nonlocal
        outerVariable = 20
        return outerVariable * 3
    
    return inner_function()

print("Non-local Variable: ", outer_function())