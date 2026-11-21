
"""
     reading and writing data means loading data from external files into a Pandas DataFrame and saving a DataFrame back into a file.
"""

import pandas as pd 

df = pd.read_csv("Test.csv")  #* Reading data from a CSV file into a DataFrame.

print("Data read from CSV file:")
print(df)

print("------------------ Reading CSV data -------------------")
# Read only the first 2 rows
df = pd.read_csv("Test.csv", nrows=2)
print("Data read from CSV file (first 2 rows):")
print(df)

print("---------------------------------------")
# Read specific columns
df = pd.read_csv("Test.csv", usecols=["name", "marks"])
print("Data read from CSV file (specific columns):")
print(df)

# Get first 3 columns - all rows
new_df = df.iloc[:, 0:3]
print("new_df : \n", new_df)
print("---------------------------------------")

# Skip the first row
df = pd.read_csv("Test.csv", skiprows=1)
print("Data read from CSV file (skip first row):")
print(df)

print("---------------------------------------")
# Specify a different separator
df = pd.read_csv("Test.csv", sep=";")
print("Data read from CSV file (different separator):")
print(df)

print("---------------------------------------")


"""
     ----------------------- Write CSV data -------------------------
"""

#? Overwritting an existing CSV file
data = {
    "name": ["Alice", "Bob", "Charlie"],
    "age": [25, 30, 35],
    "marks": [85, 90, 95],
    "city": ["New York", "Los Angeles", "Chicago"]
}

df = pd.DataFrame(data)
df.to_csv("Test.csv", index=False)  #* Writing data from a DataFrame into a CSV file.

df = pd.read_csv("Test.csv")  #* Reading data from the newly created CSV file into a DataFrame.
print("Data read from the newly created CSV file:")    
print(df)

print("-------------------------------------")

#? Save only specific columns
# df.to_csv("Test.csv", columns=["name", "marks"], index=False)

#? Use a different separator
# df.to_csv("Test.csv", sep=";", index=False)

print("-------------------------------------")
#? Appending data to an existing CSV file
data2 = {
    "name": ["Tom", "Jerry", "Oggy"],
    "age": [25, 30, 35],
    "marks": [85, 90, 95],
    "city": ["New York", "Los Angeles", "Chicago"]
}

df2 = pd.DataFrame(data2)
df2.to_csv("Test.csv", mode="a", header=False, index=False)  #* Writing data from a DataFrame into a CSV file.

df2 = pd.read_csv("Test.csv")  #* Reading data from the newly created CSV file into a DataFrame.
print("Data read from the newly created CSV file:")    
print(df2)


