"""
    Dictionaries
        Dictionaries are a collection of key-value pairs. Each key is unique and maps to a value. Dictionaries are mutable, 
        meaning you can change their content without changing their identity.
        
    Operation on Dictinaries
        1. Accessing Elements - .get, indexing
        2. Modifying Elements 
        3. Adding Elements
        4. Removing Elements
        5. Iterating through a dictionary
        6. Dictionary Comprehension
"""



person = {
    "name": "John",
    "age": 30,
    "profession": "Software Engineer"
}
print(person)

#? Accessing dictionary elements using keys
print("Person Dictionary : ", person["name"])   #* it will throw error if the key doesn't exist, while person.get("name") will return None if the key doesn't exist
print("Person Dictionary : ", person["age"])
print("Person Dictionary : ", person["profession"])

print("-----------------------------------")




#? Add new items

person["city"] = "New York"
print("Person Dictionary after adding new item : ", person)

person["to_be_deleted"] = "This will be deleted"
person["temporary"] = "This will be deleted too"

print("-----------------------------------")



#? Update existing items
person["age"] = 31              #* person.update({"age": 31, "city": "Los Angeles"})     #*  update() method can update multiple items at once
print("Person Dictionary after updating age : ", person["age"])

print("-----------------------------------")



#? Remove items

print("Person Dictionary before removing items : ", person)

del person["to_be_deleted"]             #* del keyword removes the specified key-value pair from the dictionary (doesn't return anything)
print(person.pop("temporary"))          #* pop() method removes the specified key and returns the corresponding value (return the removed value)
print("Person Dictionary after removing items : ", person)

print("-----------------------------------")



#? Check wheather a key exist

print("Is name key exist in person dictionary : ", "name" in person)
print("Is address key exist in person dictionary : ", "address" in person)

print("-----------------------------------")



#? Get all keys, values, or key-value pairs  - key, value and entries in js

print("All keys in person dictionary : ", person.keys())
print("All values in person dictinary : ", person.values())
print("All key-value pairs in person dictionary : ", person.items())


#? Itterating/Loop through a dictionary

for key, value in person.items():
    print(f"{key}: {value}")
    
print("-----------------------------------")


#? Dictionary Comprehension



#? Other functions

x = {"name": "John", "age": 30, "city": "New York"}

print(x.get("name"))                                    #* Returns the value for the specified key if it exists, otherwise returns None
x.update({"age": 31, "city": "Los Angeles"})            #* Adds or updates multiple items
print(x)
x.clear()
print(x)
