
"""
     reading and writing data means loading data from external files into a Pandas DataFrame and saving a DataFrame back into a file.
"""

import pandas as pd 

#? Pandas does not include Excel support by default. You need to install the openpyxl library to read/write Excel files.
#? python -m pip install openpyxl

df = pd.read_excel("course.xlsx")  #* Reading data from an Excel file into a DataFrame.

print("Data read from Excel file:")
print(df)



print("------------------ Reading Excel data -------------------")
# Read only the first 2 rows
df = pd.read_excel("course.xlsx", nrows=2)
print("Data read from Excel file (first 2 rows):")
print(df)


print("---------------------------------------")
# Read specific columns
df = pd.read_excel("course.xlsx", usecols=["course", "credit_hr"])
print("Data read from Excel file (specific columns):")
print(df)

print("---------------------------------------")
# Read a specific sheet
df = pd.read_excel("course.xlsx", sheet_name="Sheet1")

print("Data read from Excel file (specific sheet):")
print(df)

print("---------------------------------------")
# Read the first sheet
df = pd.read_excel("course.xlsx", sheet_name=0)
print("Data read from Excel file (first sheet):")
print(df)


print("---------------------------------------")
# Get first 2 columns - all rows
new_df = df.iloc[:, 0:2]
print("first 2 columns : \n", new_df)

print("---------------------------------------")


"""
     ----------------------- Write JSON data
"""

data = {
    "code": ["CSC101", "CSC102", "CSC103", "CSC104", "CSC105", "CSC106", "CSC107", "CSC108", "CSC109", "CSC110", "CSC111" , "CSC112"],
    "course": ["Data Structures and Algorithms", "Design and Analysis of Algorithms", "Database Management Systems", "Computer Networks", "Software Engineering", "Numerical Methods", "Mathematics", "Artificial Intelligence", "Neural Networks", "Machine Learning", "Data Science", "Statistics"],
    "credit_hr": [100, 110, 104, 93, 98, 102, 103, 98, 99, 94, 115, 100],
}

df = pd.DataFrame(data)
df.to_excel("course.xlsx", index=False)  #* Writing data from a DataFrame into an Excel file.

df = pd.read_excel("course.xlsx")  #* Reading data from the newly created Excel file into a DataFrame.
print("Data read from the newly created Excel file:")    
print(df)

print("-------------------------------------")

#? Save only specific columns
# df.to_excel("course.xlsx", columns=["code", "course"], index=False)

#? Use a different separator
# df.to_excel("course.xlsx", sep=";", index=False)

print("-------------------------------------")

#? append data to an existing Excel file
data = {
    "code": ["CSC113", "CSC114"],
    "course": ["Cloud Computing", "Cyber Security"],
    "credit_hr": [105, 110]
}

df = pd.DataFrame(data)

with pd.ExcelWriter(
    "course.xlsx",
    engine="openpyxl",
    mode="a",
    if_sheet_exists="overlay"
) as writer:

    df.to_excel(
        writer,
        index=False,
        header=False,
        startrow=writer.sheets["Sheet1"].max_row
    )
    
df2 = pd.read_excel("course.xlsx")  #* Reading data from the newly created Excel file into a DataFrame.
print("Data appended to the existing Excel file successfully.")
print(df2)