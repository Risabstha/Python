
"""
     reading and writing data means loading data from external files into a Pandas DataFrame and saving a DataFrame back into a file.
"""

import pandas as pd 



df = pd.read_json("person.json")  #* Reading data from an json file into a DataFrame.

print("Data read from Excel file:")
print(df)



"""
     ----------------------- Write JSON data
"""

data = {
    "name": [
        "John Doe", "Jane Smith", "Mike Johnson", "Emily Davis",
        "David Wilson", "Sarah Brown", "Chris Lee", "Jessica Taylor",
        "Daniel Anderson", "Laura Thomas"
    ],
    "age": [30, 25, 35, 28, 40, 32, 27, 29, 33, 31],
    "city": [
        "New York", "Los Angeles", "Chicago", "Houston", "Phoenix",
        "Philadelphia", "San Antonio", "San Diego", "Dallas", "San Jose"
    ]
}

df = pd.DataFrame(data)
df.to_json("person.json", orient="records")  #* Writing data from a DataFrame into a JSON file.

df = pd.read_json("person.json", orient="records")  #* Reading data from the newly created JSON file into a DataFrame.
print("Data read from the newly created JSON file:")    
print(df)


print("---------------------------------------")

#? append data to an existing json file
data = {
    "name": ["ram", "shyam"],
    "age": [22, 23],
    "city": ["Delhi", "Mumbai"]
}

df = pd.DataFrame(data)

# Read existing JSON data
df1 = pd.read_json("person.json")

# Combine existing and new data
df2 = pd.concat([df1, df], ignore_index=True)

# Write the combined data back to JSON
df2.to_json("person.json", orient="records", indent=4)

print("Data appended successfully!")

# Read the updated JSON
df3 = pd.read_json("person.json")
print(df3)