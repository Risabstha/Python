"""
    Numpy: (numerial python)
        It is a python library used for numerial and mathematical calculations, especially for large multidimensional arrays and matrices. 
        It provides a high-performance multidimensional array object, and tools for working with these arrays.
        
    Why Numpy?
        1. Numpy is FASTER than traditional Python lists for numerical operations.
        2. It provides a wide range of BUILTIN MATHEMATICAL FUNCTIONS to operate on arrays.
        3. It supports broadcasting, which allows for operations on arrays of different shapes.
        4. It is widely used in data science, machine learning, and scientific computing.
        
    
    Numpy creation:
        * Numpy array : np.zeros(), np.ones(), np.arange(), np.linspace(), np.empty(), np.array()
                      : np.empty() - when we need an array with 5 elements and we are going to calculate and assign every element ourselves.
    
    Numpy Operations:
        * Mathematical operations : np.add(), np.subtract(), np.multiply(), np.divide(), np.power(), np.sin(), np.cos(), np.tan(), np.log(), np.exp()
        * Slicing and indexing : array[start:stop:step], array[index]
        * Reshaping and resizing : np.reshape(array, (2,3)), np.resize(array, (3,3))
        * Aggregation/Statistical functions : np.sum(), np.mean(), np.median(), np.std(), np.var()
        * Linear algebra operations : np.add(A,B), np.subtract(A,B), np.multiply(A,B), np.dot(), np.cross(), np.linalg.inv(), np.linalg.det()
        * Random number generation : np.random.rand(), np.random.randint(), np.random.choice(), np.random.random(), np.random.randn(), np.random.seed()
        * Statistical/Aggregation functions : np.min(), np.max(), np.percentile(), np.histogram()
        
"""


import numpy as np


#? numpy array creation

#! numpy array with zeros
a = np.zeros(2)                     #* Create a 2-element array filled with zeros
print("Array with zeros:", a)

#! numpy array (matrix) with zeros
c = np.zeros((2, 3))                #* Create a 2x3 matrix filled with zeros
print("Matrix with zeros:", c)
print("Shape of matrix with zeros:", np.shape(c))

print("--------------------------------")


#! numpy array with ones
b = np.ones(3)                              #* Create a 3-element array filled with ones
print("Array with ones:", b)

c = np.ones((2, 3))                         #* Create a 2x3 matrix filled with ones
print("Matrix with ones:", c)

print("--------------------------------")


#! numpy array with empty values 
d = np.empty(4)                             #* Create a 4-element array with random uninitialized values
print("Array with empty values:", d)        #* Note: The values in the array may be random and uninitialized, so they may not be zeros or ones.    

print("--------------------------------")


#! numpy array with linspace : np.linspace(start_value, stop_value, num_of_element) - returns int /float based on the input values and number of elements
e = np.linspace(0, 10, 5)                   #* Create an array from 0 to 10 with 5 evenly spaced values - 0, 2.5, 5, 7.5, 10        || it will even work if np.linespace(10, 0, 5) - it will return 10, 7.5, 5, 2.5, 0
print("Array with linspace:", e)

print("--------------------------------")


#! numpy array with array
f = np.array([1, 2, 3, 4, 5])                #* Create a numpy array from a Python list
arr = [1, 2, 3, 4, 5]
g = np.array(arr)
print("Array with array:", f)
print("Array with array:", g)


print("--------------------------------")

#! np.arrange() : np.arange(start_value, stop_value, step_size/spacing) - return int or float based on the input values and step_size/spacing
h = np.arange(0, 11, 2.5)                      #* Create an array - from 0 to 10 with a step size of 2.5 - 0, 2.5, 5, 7.5, 10
print("Array with np.arange:", h)

print("--------------------------------")

#! numpy array with random 
#   np.random.randint( start, end, size)	        Random integers within range 
#   np.random.rand()	                            Random floats between 0 and 1
#   np.random.random()	                            Random floats between 0 and 1
#   np.random.choice()	                            Randomly select elements
#   np.random.randn()	                            Random numbers from a standard normal distribution
#   np.random.seed()	                            Set the random seed for reproducibility

np.random.seed(0)                                #* Set the random seed for reproducibility

h = np.random.randint(1, 10, size=5)             #* Create an array of 5 random integers between 1 and 10
print("Array with random.randint:", h)

i = np.random.rand(3)                            #* Create an array of 3 random floats between 0 and 1               
i2 = np.random.rand(2, 3)                        #* Create a 2x3 matrix of random floats between 0 and 1
j = np.random.random(3)                          #* Create an array of 3 random floats between 0 and 1   
j2 = np.random.random(size=(2, 3))               #* Create a 2x3 matrix of random floats between 0 and 1
print("Array with random.rand:", i)
print("Matrix with random.rand:", i2)
print("Array with random.random:", j)
print("Matrix with random.random:", j2)


array = np.array([10, 20, 30, 40, 50])
print("Random choice from array:", np.random.choice(array))                                         #* Randomly select an element from the array
print("Random choice from array:", np.random.choice(array, size=3))                                 #* Randomly select 3 elements from the array
print("Random choice from array:", np.random.choice(array, size=3, replace=False))                  #* Randomly select 3 elements from the array without replacement (same element cannot be selected twice)
print("Random choice from array:", np.random.choice(array, size=3, replace=True))                   #* Randomly select 3 elements from the array with replacement
print("Random choice from array:", np.random.choice(array, size=3, p=[0.1, 0.2, 0.3, 0.2, 0.2]))  #* Randomly select 3 elements from the array with specified probabilities


print("--------------------------------")

#? Mathmatical operations with numpy 

array = np.array([1, 2, 3, 4, 5])                    #* Create a numpy array
print("Subtracting np array : ", np.subtract(array, 1))   #* Subtract 1 from each element in the array
print("Multiplying np array : ", np.multiply(array, 2))   #* Multiply each element in the array by 2
print("Dividing np array : ", np.divide(array, 2))       #* Divide
print("Adding np array : ", np.add(array, 2))           #* Add 2 to each element in the array
print("Power of np array : ", np.power(array, 2))       #* Raise each element in the array to the power of 2
print("Sine of array:", np.sin(array))

print("--------------------------------")


#? Slicing and indexing with numpy
array = np.array([1, 2, 3, 4, 5])                       #* Create a numpy array
print("Original array:", array)
print("Slicing array [1:4]:", array[1:4])               #* Slice the array from index 1 to 3
print("Slicing array [::2]:", array[::2])               #* Slice the array with a step of 2
print("Slicing array [-1]:", array[-1])                  #* Get the last element of the array
print("Slicing array [:2]:", array[:2])                  #* Slice the array from the start to index 1

print("--------------------------------")



#? Reshaping and resizing with numpy
array = np.array([1, 2, 3, 4, 5, 6])                    #* Create a numpy array

#! Reshaping changes the structure (dimensions) of an array without changing the number of elements.
print("Rsahaping array to 2x3:", np.reshape(array, (2, 3)))         #* Reshape the array to 2x3 - (3,3) will give error because the reshape doesn't change the number of elements in the araay

#! Resizing changes the dimensions of an array and can change the total number of elements.
print("Resizing array to 3x2:", np.resize(array, (3, 3)))           #* Resize the array to 3x3 - resize can change the number or elements in array

print("--------------------------------")


#? Aggregation functions with numpy
array = np.array([1, 2, 3, 4, 5])

print("Sum of np array : ", np.sum(array))                  #* Sum of all elements in the array    
print("Mean of np array : ", np.mean(array))                #* Mean of all elements in the array
print("Median of np array : ", np.median(array))            #* Median of all elements in the array
print("Standard deviation of np array : ", np.std(array))   #* Standard deviation of all elements in the array
print("Variance of np array : ", np.var(array))             #* Variance of all

print("--------------------------------")


#? Linear algebra operations with numpy
A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6], [7, 8]])

A_cross = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
B_cross = np.array([[9, 8, 7], [6, 5, 4], [3, 2, 1]])

print("Matrix A:\n", A)
print("Matrix B:\n", B)
print("Matrix A + Matrix B:\n", np.add(A, B))
print("Matrix A - Matrix B:\n", np.subtract(A, B))
print("Matrix A * Matrix B:\n", np.multiply(A, B))
print("Matrix A . Matrix B:\n", np.dot(A, B))
print("Matrix A x Matrix B:\n", np.cross(A_cross, B_cross))             #* can only use 3x3 or more dimensionalvectors for cross product, so it will give error for 2D matrices
print("Inverse of Matrix A:\n", np.linalg.inv(A))
print("Determinant of Matrix A:\n", np.linalg.det(A))

print("--------------------------------")



#? Statistical functions with numpy

A = np.array([1, 2, 3, 4, 5])
print("Minimum of np array : ", np.min(A))                  #* Minimum of all elements
print("Maximum of np array : ", np.max(A))                  #* Maximum of all elements
print("Percentile of np array : ", np.percentile(A, 40))    #* 40th percentile of all elements ( (40/100) * (n-1)th element in the sorted array = position(index) , where n is the number of elements in the array)
print("Histogram of np array : ", np.histogram(A))          #* Histogram of all,Counts how many values fall into different groups.
                                                            #* Histogram returns two arrays: the first array contains the counts of values in each bin, and the second array contains the bin edges.
                                                            #*      hist: Number of elements in each bin (frequency).
                                                            #*      bins: Boundaries of each bin (ranges). 