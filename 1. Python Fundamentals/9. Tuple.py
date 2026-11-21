"""
    Tuple is a collection which is ordered and unchangeable. In Python tuples are written with round brackets.
    It is non mutable list
    
    Operation on Tuple   
    1. Accessing Elements - .get or indexing
    2. Slicing
    3. Counting the number of occurrences of an element in a tuple - .count()
    4. Finding the index of an element in a tuple - .index()
    5. Creating new tuple based on existing one - concatenation
    6. Tuple unpacking (like destructuring in JS)
    7. Other operations on tuple : max, min, len, sum, sort, reverse, etc.
"""


#? Creating a tuple
my_tuple = (1, 2, 4, 6, 6, 7, 9, 12)

print("Tuple : ", my_tuple)

#? Accessing tuple elements using indexing
print("Tuple my_tuple.get(4) : ", my_tuple[4])        #* it will return null if the index doesn't exist,
print("Tuple my_tuple[4] : ", my_tuple[4])            #* it will throw error if the index doesn't exist


print("-----------------------------------")


#? checking whether an element is in the tuple or not
print("Is 6 in my_tuple : ", 6 in my_tuple)         #* check whether an element is in the tuple or not, returns True or False
print("length of tuple : ", len(my_tuple))          #* returns the length of the tuple
print("Tuple : ", my_tuple)

print("-----------------------------------")



#? Slicing a tuple

print("Slicing my_tuple[2:5] : ", my_tuple[2:5])        #* returns a new tuple with elements from index 2 to 4
print("Slicing my_tuple[:5] : ", my_tuple[:5])          #* returns a new tuple with elements from index 0 to 4
print("Slicing my_tuple[2:] : ", my_tuple[2:])          #* returns a new tuple with elements from index 2 to the end
print("Slicing my_tuple[::3] : ", my_tuple[::3])        #* returns a new tuple with every second element

print("-----------------------------------")



#? Counting the number of occurrences of an element in a tuple
print("Count of 6 in my_tuple : ", my_tuple.count(6))        #* returns the number of occurrences of an element in a tuple

print("-----------------------------------")


#? Finding the index of an element in a tuple
print("Index of 6 in my_tuple : ", my_tuple.index(6))        #* returns the index of the first occurrence of an element in a tuple

print("-----------------------------------")



#? Creating new tuple based on exising one

my_tuple = my_tuple + (15, 16, 17)        #* creating new tuple by adding elements to existing tuple
print("New Tuple : ", my_tuple)           #* creates new tuple with same name and added element 

print("-----------------------------------")



#? Tuple unpacking (like destructuring in JS)

new_tuple = ("John", 30, "Software Engineer")

name, age, profession = new_tuple        #* unpacking the tuple into variables
print("Name : ", name)
print("Age : ", age)
print("Profession : ", profession)

print("-----------------------------------")


#? Other operations on tuple : max, min, len, sum, sort, reverse, etc.