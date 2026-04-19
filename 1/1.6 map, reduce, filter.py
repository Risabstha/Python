
# map
nums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# list is reserved keyword
result = list(map(lambda x: x**2, nums))      # map(function, iterable) - applies the function to each element of the iterable and returns a map object (which is an iterator)
print(result)


# filter
result = list(filter(lambda x: x%2 == 0, nums))   # filter(function, iterable) - filters the elements of the iterable based on the function and returns a filter object (which is an iterator)
print(result)


# reduce, need to import reduce from functools module
from functools import reduce

nums = (1,2,3,4,6,7,8,9,10)         # can be done on tuple, list,
total = reduce(lambda a, b: a + b, nums)
print(total)


# list_of_tuples = [("a", 1), ("b", 2), ("c", 3)]


obj = { "a": 1, "b": 2, "c": 3}          # can be done on dictionaries as well, it will take the keys as input for map and filter functions
result = dict(map(lambda item: (item[0], item[1]**2), obj.items()))     # map(function, iterable) - applies the function to each element of the iterable and returns a map object (which is an iterator)
                    # converts dict into list of tuples: [('a', 1), ('b', 2), ('c', 3)]
print(result)