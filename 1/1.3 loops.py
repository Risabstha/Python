
# using range to create a loop that will iterate 5 times, starting from 0 to 4
for x in range(5):
    print( "using range: ",x)
    
    
# using list
fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print("using list:", fruit)
    
    
# using tuples
fruits = ("apple", "banana", "cherry")
for fruit in fruits:
    print("using tuple:", fruit)
    

# using sets
fruits = {"apple", "banana", "cherry"}
for fruit in fruits:
    print("using set:", fruit)
    
    
# using dict
person = {"name": "John", "age": 30, "city": "New York"}
for key in person:
    print("using dict key:", key)       # returns the key of the dist.
    print("using dict value:", person[key])
    
    
# Iterating over a string
for char in "hello":
    print(char)
    

# while 
i = 0
while i < 5:
    print("using while loop: ", i)
    i += 1
