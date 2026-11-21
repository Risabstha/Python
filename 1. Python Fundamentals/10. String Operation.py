"""
    String Operations 
        1. Concatenation
        2. Repetition
        3. Indexing
        4. Slicing
        5. Length
        6. Changing case : upper, lower, swapcase, title, capitalize
        7. Searching within a string (.index, .find, .count)
        8. Replacing text
        9. Splitting and Joining
        10. Stripping whitespace 
        11. check string contents   (.isalnum, .isalpha, .isdigit, .islower, .isupper, .isspace)
        12. String comparision
        13. Starts with and Ends with
        
"""

x = "Hello"
y = "World"

#? Concatenation
#! Joins 2 string

z = x + " " + y
print( "Concatinate Hello and world :", z)

print("-----------------------------")



#? Repetition
#! Repeats the string for given number of times

z = "Yeet" * 3
print( "Repetition of Hello 3 times :", z)      #* xxx

print("-----------------------------")


#? Indexing
#! Accessing individual characters in a string using their index

print("Indexing x[3] : ", x[3])      #* l

print("-----------------------------")


#? Slicing
#! Extracting a portion of the string using start and end indices

print("Slicing x[1:4] : ", x[1:4])      #* ell
print("Slicing x[:3] : ", x[:3])      #* Hel
print("Slicing x[2:] : ", x[2:])      #* l
print("Slicing x[::2] : ", x[::2])      #* Hlo

print("-----------------------------")



#? Length
#! Returns the number of characters in the string

print("Length of x : ", len(x))      #* 5

print("-----------------------------")


#? Changing case : upper, lower, swapcase, title, capitalize
#! Converts the string to different cases

print("Lowercase of x : ", x.lower())      #* hello - all lowercase
print("Uppercase of x : ", x.upper())      #* HELLO - all uppercase
print("Swapcase of x : ", x.swapcase())    #* hELLO - swap lower to upper and vice versa 
print("Title of x : ", x.title())          #* Hello - first letter of each word is uppercase and converts the remaining characters to lowercase (Hello World)
print("Capitalize of x : ", x.capitalize())  #* Hello  - Makes the first character uppercase and converts the remaining characters to lowercase. (Hello world)

print("-----------------------------")


#? Searching within a string
#! Finds the index of a substring within the string

print("Index of 'l' in x : ", x.index('l'))      #* 2 - returns the index of first occurrence of 'l'
print("Count of 'l' in x : ", x.count('l'))      #* 2 - returns the number of occurrences of 'l'

print("-----------------------------")




#? Replacing text
#! Replaces a substring with another substring

print("Replace 'l' with 'x' in x : ", x.replace('l', 'x'))      #* Hexxo - replaces all occurrences of 'l' with 'x'

print("-----------------------------")



#? Splitting and Joining
#! Splits the string into a list of substrings and joins a list of strings into a single string
#! Use join() to combine a list of strings into one string.

z = "Hello World"
new =  z.split()                       #* split() by default splits a string using whitespace , ie, split(" ")
print("Split z by space : ", new)      #* ['Hello', 'World'] - splits the string into a list of substrings based on the space character
print("Join z : ", " ".join(new))      #* Hello World - joins the characters of the string with ' ' as a separator

print("-----------------------------")



#? Removing whitespace
#! Removes leading and trailing whitespace from the string

text = "   Hello World   "
print("Original text : ", text)      #*    Hello World
print("Stripped text : ", text.strip())       #* "Hello World" - removes leading and trailing whitespace
print("Stripped text left : ", text.lstrip())      #* "Hello World   " - removes leading and trailing whitespace
print("Stripped text right : ", text.rstrip())      #* "   Hello World" - removes leading and trailing whitespace

print("-----------------------------")



#? check string contents
#! Checks if the string contains only certain types of characters

print("Is x alphanumeric? : ", x.isalnum())     #* True - checks if the string contains only alphanumeric characters (contain both letter and digit)
print("Is x alphabetic? : ", x.isalpha())       #* True - checks if the string contains only alphabetic characters
print("Is x digit? : ", x.isdigit())            #* False - checks if the string contains only numeric characters
print("Is x lowercase? : ", x.islower())        #* False - checks if the string contains only lowercase characters
print("Is x uppercase? : ", x.isupper())        #* True - checks if the string contains only uppercase characters
print("Is x whitespace? : ", x.isspace())       #* False - checks if the string contains only whitespace characters

print("-----------------------------")



#? String comparison
#! Compares two strings 

a = "Hello"
b = "World"

print("Is a equal to b? : ", a == b)      #* False - checks if a is equal to b
print("Is a not equal to b? : ", a != b)      #* True - checks if a is not equal to b
#* Initially for <, > , <=, >= operators, Python compares the first character of both strings. If they are equal, it moves to the next character and so on until it finds a difference or reaches the end of one of the strings.
print("Is a less than b? : ", a < b)      #* True - checks if a is less than b
print("Is a greater than b? : ", a > b)      #* False - checks if a is greater than b
print("Is a less than or equal to b? : ", a <= b)      #* True - checks if a is less than or equal to b
print("Is a greater than or equal to b? : ", a >= b)      #* False - checks if a is greater than or equal to b

print("-----------------------------")



#? Starts with and Ends with
#! Checks if the string starts or ends with a specific substring

text = "Python programming"

print(text.startswith("Python"))  # True
print(text.endswith("ing"))       # True