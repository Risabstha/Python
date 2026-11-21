"""
    Sets
        Sets are a collection of unique elements. They are mutable, meaning you can change their content without changing their identity.
        
        1. Sets cannot have duplicate values, 
        2. Order are preserved in sets (insertion order is preserved),
        3. Itterable ( we can loop through the set using for loop),
        
        Operations on Sets:
            1. Adding elements to a set
            2. Removing elements from a set
            3. Check whether an element is in the set or not
            4. Removing duplicates from a list using set
            5. Set operations - union, intersection, difference, symmetric difference
"""


#? Creating a set
my_set = {1, 2, 3, 4, 5, 6, 6, 7, 7, 7, 0, 9}       #* set auto removes the duplicates



#? Operations 
#? Adding, removing, update,  check whether elements are in a set and remove duplicate from list

#! adding elements to a set
my_set.add(16)          #* add() method adds a single element to the set at the end

#! remove elements from a set
my_set.remove(3)       #* remove() method removes a specific element from the set, if the element is not present it will raise a KeyError
my_set.discard(9)      #* discard() method removes a specific element from the set, if the element is not present it will do nothing and will not raise an error
my_set.pop()           #* pop() method removes a random element from the set and returns it, if the set is empty it will raise a KeyError

#! check whether an element is in the set or not
6 in my_set            #* check whether an element is in the set or not, returns True or False

#! update() method adds multiple elements to the set at once
my_set.update([10, 11, 12])        #* update() method adds multiple elements to the set at once

print("Set after adding and removing elements : ", my_set)

my_set.clear()          #* clear() method removes all elements from the set, making it empty
print("Set after clearing all elements : ", my_set)



#! Removing duplicates from a list using set

array = [1, 2, 3, 4, 5, 6, 6, 7, 7, 7, 0, 9]        #* list with duplicate values

unique = list(set(array))                           #* convert list to set to remove duplicates, then convert back to list
print("List after removing duplicates : ", unique)


print("-----------------------------------")




#? Set operations - union, intersection, difference, symmetric difference

A = {1, 2, 3, 4, 5}
B = {4, 5, 6, 7, 8}

print("Set A : ", A)
print("Set B : ", B)

#! intersection - returns a set that contains all items that are present in both sets
print("Intersection of A and B : ", A & B)        #* intersection() or, A & B

#! union - returns a set that contains all items from both sets, without duplicates
print("Union of A and B :", A | B)             #* union() or, A | B

#! difference - returns a set that contains all items that are present in the first set but not in the second set
print("Difference of A and B :", A - B )          #* difference() or, A - B

#! symmetric difference - returns a set that contains all items that are present in either set, but not in both
print("Symmetric difference of A and B :", A ^ B)      #* symmetric_difference() or, A ^ B