
# python is dynamically typed language, we don't need to declare the type of variable, it will be inferred by the value assigned to it.
x = 10                  # immutable variable, integer
print("Int:", x)
x = 10.5
print("Float:", x)
x = True                  
print("Bool:", x)
x = "Hello World"
print("Str:", x)co
 
 
 
 # dictionary / object - mutable variable, we can change the value of dictionary, we can add, remove, update the value of dictionary.
x = {"name": "John", "age": 30}  
print("dict before: ",x)
x["name"] = "Cena"              # we can only access dict using []
print("dict after change: ", x)
print("keys of dict : ",x.keys())                          # dict_items([('a', 1), ('b', 2), ('c', 3)])
print("values of dict : ",x.values())                      # dict_values(['Cena', 30])
print("items of dict : ",x.items())                        # dict_items([('name', 'Cena'), ('age', 30)])    
                                                           # dict_items() : creates list of tuples,- [('name', 'Cena'), ('age', 30)]


# list / array - mutable variable, we can change the value of list, we can add, remove, update the value of list.
x = [1, 2, 3, 4, 5]  
print("list before: ",x)
x[2] = 10
print("list after change: ",x)



# tuple  - immutable list
x=(1, 2, 3, 4, 5)  
print("tuple x[4] : ", x[4])
# x[2] = 10   - error❌❌




# sets - mutable variable, we can change the value of set, we can add, remove, update the value of set.
# removes duplicates and orders the collection of items, 
# we can't access the value of set using index,
# we can only access the value of set using loops or by converting into list(set) then access.
x = {1, 6, 3, 4, 5, 4}
print("set before: ",x)
x.add(6)  # we can only add value to set using add() method
print("set after add: ",x)
x.remove(3)  # we can only remove value from set using remove() method
print("set after remove: ",x)
print("set after clear: ",x.clear())  # we can only clear the set using clear() method




# python has no such things as maps like in js, closest is dict