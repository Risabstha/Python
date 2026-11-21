"""
    List
        It is a sequence datatype that can hold a collection of items. Lists are mutable, meaning you can change their content without changing their identity. They are defined using square brackets [].

    Operation on List
        1. Accessing Elements - indexing, slicing
        2. Modifying Elements
        3. Adding Elements  - .append(), .insert(), .extend()
        4. Removing Elements - .remove(), .pop(), clear(), del
        5. Slicing
        6. Accessing index of element in list
        7. Sort and reverse list
        8. List Comprehension
        
"""


List = [1, 2, 3, 4, 5]                          #* List of integers 
List2 = ["apple", "banana", "cherry", "avocardo", "guava", "pineapple"]           #* List of strings
List3 = [1, "apple", 3.14, True]                #* List of mixed data types



#? Accessing list elements using indexing
print("List of integers : ", List)
print("List[3] : ", List[3])

print("List of strings : ", List2)
print("List2[2] : ", List2[2])

print("List of mixed data types : ", List3)
print("List3[3] : ", List3[3])

print("-----------------------------------")



#? Get the index of an element in the list
print("Index of 3 in List : ", List.index(3))
print("Index of 'banana' in List2 : ", List2.index("banana"))
print("Index of 'cherry' in List2 : ", List2.index("cherry"))

print("-----------------------------------")



#? Modifying list elements

List[0] = 10
print("Modified List of integers : ", List)

List2[1] = "blueberry"
print("Modified List of strings : ", List2)

List3[3] = False
print("Modified List of mixed data types : ", List3)

print("-----------------------------------")



#? Adding list elements

List.append(6)                  #* Adding an element to the end of the list
List2.insert(1, "orange")       #* Adding an element at a specific index (and shifting the rest of the elements to the right)
List3.extend([2, 3, 4])         #* Adding multiple elements to the end of the list

print("List after appending elements : ", List)
print("List2 after inserting elements : ", List2)  
print("List3 after extending elements : ", List3)

print("-----------------------------------")



#? Removing elements from the list

newList = ["apple", "banana", "cherry", "date", "fig"]

List.remove(4)                              #* (by value) Removes the first occurrence of the value 4 from the list
print("List2.pop(2) : ", List2.pop(2))      #* Removes the element at index 2 and returns it
print("List2.pop() : ", List2.pop())        #* Removes the last element from the list    
newList.clear()                             #* Removes all elements from the list
del List3[1]                                #* Deletes the element at index 1 (doesn't return the remvoed element like pop() does)

print("List after removing elements : ", List)
print("List2 after removing elements : ", List2)
print("List3 after removing elements : ", List3)
print("newList after removing elements : ", newList)
print("List2.pop() : ", List2.pop())

print("-----------------------------------")



#? Sort and reverse list

print("List before sorting : ", List)
List.sort()
print("List after sorting : ", List)         #* Returns a new sorted list without modifying the original list
List.reverse()
print("List after reversing : ", List)    #* Returns a new reversed list without modifying the original list

print("List2 before sorting : ", List2)
List2.sort()
print("List2 after sorting : ", List2)       #* Returns a new sorted list without modifying the original list
List2.reverse()
print("List2 after reversing:", List2)    #* Returns a new reversed list without modifying the original list

print("------------------------------------")



#? Slicing lists
#! Slicing lets you get a portion of a list.
#* The slicing syntax is: list[start:stop:step]
#*      start: Where to start (default is 0).
#*      stop: Where to stop (default is the end of the list).
#*      step: How many positions to jump each time .

#* Slicing are applied on reversed list here
print("List of numbers  List[2:4]:", List[2:4])             #* Returns a new list containing elements from index 2 to 3 (4 is not included)
print("List of strings List2[1:4]:", List2[1:4])            #* Returns a new list containing elements from index 1 to 4 (5 is not included)

print("List of numbers List[:3]: ", List[:3])
print("List of number List[1:]: ", List[1:])

print("List3 : ", List3)
print("List of mixed data types List3[::2]:", List3[::2])   #* determines the interval between selected elements.  By default, the step is 1, Changing the step allows you to skip elements 

print("-----------------------------------")


#? List comprehension
#! List comprehension is a short and clean way to create a new list from an existing sequence, such as a list or a range of numbers.

#* SYNTAX: [expression for item in iterable]

square = [ i ** 2 for i in range(1, 11)]          #* Creates a new list containing the squares of numbers from 1 to 10

print("List of squares : ", square)