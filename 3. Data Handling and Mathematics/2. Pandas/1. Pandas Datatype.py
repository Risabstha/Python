
"""
    Pandas:
        Pandas is a Python library used for data manipulation and data analysis.
        
    Pandas helps you:
        - Read data from files (CSV, Excel, JSON, SQL, etc.).
        - Organize data into rows and columns.
        - Filter and search data.
        - Clean missing or incorrect data.
        - Calculate statistics.
        - Group and summarize data.
        - Merge multiple datasets.
"""


import pandas as pd

"""
    Understanding Pandas data structures
    => Pandas mainly provides two important data structures:
        1. Series
        2. DataFrame
        
        ? Series
            A Series is a one-dimensional labeled array.
            Think of it as a single column in an Excel spreadsheet.
            
        ? DataFrame
            A DataFrame is a two-dimensional labeled data structure containing rows and columns.
            Think of it as an Excel spreadsheet or a database table.
"""

numbers = pd.Series([10,20,30,40,50])

print("Panda series:",numbers)

#?  We can also provide your own index:
numbers_with_index = pd.Series([10,20,30,40,50], index=["i", "ii", "iii", "iv", "v"])
print("Panda series with custom index:",numbers_with_index)


print("---------------------------------------")

data = {
    "Name": ["Ram", "Shyam", "Hari", "Sita"],
    "Age": [22, 25, 28, 24],
    "Salary": [25000, 30000, 40000, 35000]
}

df = pd.DataFrame(data, index=["emp1", "emp2", "emp3", "emp4"])  #* Creating a DataFrame with custom index.
print("Panda DataFrame:")
print(df)

print("---------------------------------------")

print("Accessing a single column of dataframe:")
print(df["Name"])

print("---------------------------------------")

print("Accessing multiple columns of dataframe:")
print(df[["Name", "Salary"]])



"""
    Accessing rows using loc and iloc of Pandas DataFrame:
    
    These are two important Pandas concepts.
        loc → Access rows using their index labels.
        iloc → Access rows using their integer positions. (for default index loc and iloc looks same but)  -> It is usefull when the index labels are not integers or are not in order.
"""

print("---------------------------------------")
print("Accessing rows using loc: df.loc[emp2] : \n", df.loc["emp2"])                        #* Returns the row whose index label is emp2.

print("---------------------------------------")
print("Accessing multiple rows using loc: df.loc[[0, 2]] : \n", df.loc[["emp3", "emp4"]])     #* Returns the rows whose index labels are 0 and 2.

print("---------------------------------------")
print("Accessing rows using iloc: df.iloc[2] : \n", df.iloc[2])                     #* Returns the third row.

print("---------------------------------------")
print("Accessing multiple rows using iloc: df.iloc[[1, 3]] : \n", df.iloc[[1, 3]])  #* Returns the second and fourth rows.

print("---------------------------------------")


#? Basic DataFrame operations
# First 5 rows
df.head()

# Last 5 rows
df.tail()

# Number of rows and columns
df.shape

# Column names
df.columns

# Data types of columns
df.dtypes

# Information about the DataFrame
df.info()

# Statistical summary
df.describe()


#? Filtering data

high_salary = df[df["Salary"] > 30000]          #* Filtering rows where the Salary column is greater than 30000.

print(high_salary)

result = df[
    (df["Age"] > 23) &
    (df["Salary"] > 30000)
]



