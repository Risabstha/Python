import pandas as pd

""" 
pandas can be used for : 
    - reading/writing data from/to various file formats (CSV, Excel, JSON, etc.)
    - data cleaning and manipulation (handling missing values, filtering, sorting, etc.)
                df.dropna()              # Remove missing values
                df.fillna(0)             # Replace missing values
                df.drop_duplicates()     # Remove duplicates
                df.rename(columns={"old": "new"})
    - data analysis and visualization (grouping, aggregation, plotting, etc.)
                df.describe()      # Summary statistics
                df["salary"].mean()
                df["age"].max()
                df["age"].min()
    - sorting and ranking data
                df.sort_values(by="age", ascending=False)
    - create new columns based on existing data
                df["bonus"] = df["salary"] * 0.1
    - Merging Data (Like SQL JOIN)
                df1.merge(df2, on="id", how="inner")
    - Visualization (Basic)
                df.plot(kind="line")
                df.plot(kind="bar")
    - and many more features for data manipulation and analysis.
"""
# Read a CSV file into a DataFrame(df)
df = pd.read_csv("C:\\Project\\python_basics\\testing.csv")
# df = pd.read_excel("data.xlsx")
# df = pd.read_json("data.json")

### Display the first 7 rows of the DataFrame
print(df.head(7))
# df.head()       # first 5 rows
# df.tail(3)      # last 3 rows
# df.info()       # summary of DataFrame
# df.describe()   # stats for numeric columns
# df.shape        # rows, columns
# df.columns      # column names
# df.index        # row labels



### saved the DataFrame to a new CSV file
# df.to_csv("output.csv")
# df.to_excel("output.xlsx")



# selecting a column
print(df.columns)     # prints all column name

df.columns = df.columns.str.strip()  # remove leading/trailing spaces from column names
print("value column :",df['value'])    # prints the "value" column, result : index(auto generated), value