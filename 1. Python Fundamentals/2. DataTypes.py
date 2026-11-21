"""
    Data Types in Python:
        Numeric Types: int, float, complex
        Sequence Types: list, tuple, range
        Text Type: str
        Set Types: set, frozenset
        Mapping Type: dict
        Boolean Type: bool
        None Type: NoneType
        Binary Types: bytes, bytearray, memoryview\
            
    Immutable (values cannot be modified)
"""

#? Numeric Types
x = 10                 #* integer
y = 10.5               #* float
z = 3 + 4j             #* complex number

x = 29
print("Value of x:", x)
print("Value of y:", y)
print("Value of z:", z)
print("Type of x:", type(x))
print("Type of y:", type(y))
print("Type of z:", type(z))
# print(z)        # (3+4j)
# print(z.real)   # 3.0
# print(z.imag)   # 4.0

print("-----------------------------------")



#? Boolean Type
x = True

print("Value of x:", x)
print("Type of x:", type(x))

print("-----------------------------------")



#? Text Type
x="Hello World"

print("Value of x:", x)
print("Type of x:", type(x))

print("-----------------------------------")



#? Sequence Types 
#? The main difference is that a list is mutable, while a tuple is immutable.
#! list - mutable variable
x = [1, 2, 3, 4, 5]     #* list - array
x[3] = 10
print("Value of x[3]:", x[3])
print("Type of x:", type(x))

#! tuple - immutable list
y = (1, 2, 3, 4, 5)     #* tuple - immutable list
print("Value of y[3]:", y[3])
print("Type of y:", type(y))

#! range - mutable variable
z = range(6)            #* range from 0 to 5
print("Value of z:", z)
print("Value of z[3]:", z[3])
print("Type of z:", type(z))

print("-----------------------------------")



#? Mapping Type
#! dictionary / object - mutable variable

x = {"name": "John", "age": 30}
x["name"] = "Jane"
print("Value of x:", x)
print("Type of x:", type(x))
print("Value of x['name']:", x["name"])         # we can only access dict using []

print("-----------------------------------")


#? Set Types
#! set - mutable variable 
#* Sets cannot have duplicate values, 
#* Order are preserved in sets (insertion order is preserved),
#* Itterable ( we can loop through the set using for loop),
x = {1, 6, 3, 4, 5, 4}     #* set - mutable variable, we can change the value of set, we can add, remove, update the value of set.

x.add(6)                #  add value to set 
x.update([7, 8, 9])     #  add multiple values to set
x.pop()                 #  remove random value from set 
x.remove(3)             #  remove value from set, Removes the element if it exists; if it does not exist, it raises a KeyError exception
x.discard(1)            #  discard value from set, Removes the element if it exists; if it does not exist, it does nothing and raises no error.
x.clear()               #  clear the set 
len(x)                  #  length of set
y = x.copy()            #  create a shallow copy of the set
1 in x                  #  check if value is in set


#! frozenset - immutable set (It is immutable version of set)
y = frozenset([1, 2, 3, 4, 5])

len(y)                  #  length of frozenset
z = y.copy()            #  create a shallow copy of the frozenset
4 in y                  #  check if value is in frozenset
                        # * other operations cannot be performed on frozenset as it is immutable, like add(), remove(), discard(), clear(), pop(), update() etc.
                        
                        
print("-----------------------------------")



#? Binary Types
#! bytes - immutable variable
x = b"First"

print("Value of x:", x)
print("Type of x:", type(x))
print("length of x:", len(x))
print("Value of x[0]:", x[0])   #* gives ascii value of first character in bytes

#! bytearray - mutable variable
x = bytearray(b"FirstH")

x.append(79)            #* append bytes to bytearray
z = x.copy()            #* create a shallow copy of the bytearray
x.remove(72)            #* remove bytes from bytearray
x[0] = 72               #* changing the first character to 'H' (ASCII value 72)
print("Value of x:", x)
print("Type of x:", type(x))
print("length of x:", len(x))
print("Value of x[0]:", x[0])   #* gives ascii value of first character in bytearray
print("Value of x:", x)

#! memoryview - mutable variable, Access binary data without copying it
x = memoryview(x)

print("Value of x:", x)         #* gives the memory address of the bytearray
print("Type of x:", type(x))
print("Value of x[0]:", x[0])   #* gives ascii value of first character in memoryview



print("-----------------------------------")



#! None Type
x = None
 
print("Value of x:", x)
print("Type of x:", type(x))