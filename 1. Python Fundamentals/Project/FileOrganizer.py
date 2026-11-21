from pathlib import Path
import shutil

#? folder where files are located
folder = Path("files")

categories = {
    ".pdf": "Documents",
    ".txt": "Documents",
    ".docx": "Documents",
    ".jpg": "Images",
    ".jpeg": "Images",
    ".png": "Images",
    ".gif": "Images",
    ".mp4": "Videos",
    ".mkv": "Videos",
    ".py": "Code",
    ".js": "Code",
    ".html": "Code",
    ".ts": "Code",
    ".tsx": "Code",
    ".jsx": "Code",
}


#? Folder where files will be organized into subfolders based on their categories. If the folder doesn't exist, it will be created.
organized = Path("organized")
organized.mkdir(parents=True, exist_ok=True)


#? subfolder for each category
folder_categories = [ category.strip() for category in categories.values() ]    #* strip() removes any leading or trailing whitespace from the category names.
for category in folder_categories:
    (organized / category).mkdir(parents=True, exist_ok=True)                   #* Create the folder if it doesn't exist, parents=True means create all missing parent folders too, exist_ok=True means don't raise an error if the folder already exists.



for file in folder.iterdir():               #* gives the path of each file in the folder, iterating through all files in the specified folder.
    try:
        if file.is_file():                      #* The is_file() method checks whether the path points to a file.
            extensions = file.suffix.lower()
            category = categories.get(extensions, "Others")
            
            destination_file = organized / category / file.name
            print(f"Destination file path: {destination_file}")  #* Print the destination file path for debugging purposes.
            if destination_file.exists():                           #* Check if the  file already exists.
                print(f"File {file.name} already exists in {category}. Skipping.")
                continue
            
            #? shutil.move() is a Python function that moves a file or directory from one path to another.
            #? syntax : shutil.move(source, destination)
            shutil.move(str(file), str(destination_file))           #* move the file to destination folder,
            print(f"File: {file.name} | Extension: {extensions} | Category: {category}")
    
    except Exception as e:
        print(f"Error processing file {file.name}: {e}")
        
        