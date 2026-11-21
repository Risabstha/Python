
"""
    File Handling in Python
    
    File handling means using Python to create, read, write, and modify files stored on your computer.
    
    
    Difference between write() and write_text() => we need to open file before write(), but for write_text() we can directly write to the file without opening it first (write_text does it automatically).\
         
    
    writting on an existing file overwrites the existing content, while appending adds new content to the end of the file without removing the existing content.     
    
"""

#? Create folder and file

from pathlib import Path

folder = Path("4. File Handling")

folder.mkdir(exist_ok=True)         #* Create folder if it doesn't exist

file = folder / "example.txt"

file.touch()                        #* Create the file if it doesn't exist



#? difference between write() and write_text() => we need to open file before write(), but for write_text() we can directly write to the file without opening it first (write_text does it automatically).
with file.open("w", encoding="utf-8") as f:              #* Open the file in write mode or with open("file", "w") as f:
    f.write("Hello, this is an example file.\n")
    f.write("This file is created using Python.\n")

with file.open("r", encoding="utf-8") as f:              #* Open the file in read mode or with open("file", "r") as f:
    content = f.read()
    print("File content:")
    print(content)

print("-----------------------------")

with file.open("a", encoding="utf-8") as f:              #* Open the file in append mode or with open("file", "a") as f:
    f.write("This line is appended to the file.\n")
    
with file.open("r", encoding="utf-8") as f:              #* Open the file in read mode or with open("file", "r") as f:
    content = f.read()
    print("File content:")
    print(content)


#? .load vs .read
#* .read => A method on the file object
#* .load => A function from the json module that takes a file object