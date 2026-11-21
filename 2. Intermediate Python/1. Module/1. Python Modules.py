
"""
    A module is simply a Python file (.py) containing code that you can reuse in another Python file.
    
    1. Python modules
        What to learn about modules
        - import module                                     #* if module.py file is on same directory as the script  (module.py is a module file here)
        - from module import function                       #* if module.py file is on same directory as the script and you want to import a specific function
        - import module as alias                            #* if you want to give a module a shorter or more convenient name (alias is another name given to a module, function, or object so you can refer to it using that name.)
        - Importing variables, functions, and classes       #* import module , import module.add, import.subtact,etc
        - Creating your own modules                         #* module.py is our own module file here, (math_operation.py is our own module file here)
        - Module naming and file organization               #* A module is a .py file. Its filename becomes the module name you normally use when importing it. File organization is important for keeping your codebase clean and maintainable. 
        - How Python searches for modules (sys.path)        #* sys.path contains a list of directories where Python looks for modules to import, Creating a Python module does not add it to sys.path. Python needs the module's directory to be somewhere it searches for imports.
        - Module caching (sys.modules)                      #* sys.modules - When Python imports a module, it stores the loaded module object in sys.modules, a dictionary. (print("math_op" in sys.modules))
        - The if __name__ == "__main__" : pattern            #* It is a pattern used to make some code run only when a Python file is executed directly, rather than when it is imported as a module.
    
   
   ! python module import cases:
        1. Both files in the same folder
        
            my_project/
                ├── 1. Python Modules.py
                └── math_operations.py
            ----------------------------------
            import math_operations
            print(math_operations.add(10, 20))
        
        
        2. The module is inside a subfolder
        
            my_project/
                ├── 1. Python Modules.py
                └── utils/
                    └── math_operations.py
            ----------------------------------        
            from utils import math_operations
            print(math_operations.add(10, 20))
            
    
        3. The files are in completely different folders
        
            project_A/
                └── main.py

            project_B/
                └── math_operations.py
            ----------------------------------
            By default, main.py usually cannot import math_operations.py directly, because project_B isn't automatically on Python's module search path.
            You can make it work by, for example:
                - Installing project_B as a package.
                - Adding the appropriate directory to Python's module search path.
                - Setting PYTHONPATH appropriately.
                
        4. The module is in grandparent folder of the script
        
            project/
                ├── module.py
                └── script/
                    └── main.py
            ----------------------------------
            Option 1: Import directly
                    
                    Inside script/main.py:    import module
                    
                    If you run main.py from the project directory using: " python -m script.main "
                    However, if you run the file directly: " python script/main.py ", it will raise an ImportError because the script is not being run as part of a package.
                    
            Option 2: Add the parent directory to sys.path
                    If you want to run main.py directly, you can add the project directory to the module search path:
                    
                        import sys
                        from pathlib import Path

                        project_dir = Path(__file__).resolve().parent.parent    #* parent.parent == parents[1]       get the grandparent directory of the current file (main.py)       
                        sys.path.insert(0, str(project_dir))

                        import module

                        module.greet()
                        
                        
                       #! project_dir = Path(__file__).resolve().parent.parent              
                        #* Step 1: __file__ = __file__ is a special Python variable that usually contains the path of the current Python file.
                        #* Step 2: Path(__file__) = Path() comes from Python's built-in pathlib module. It turns the path into a Path object, which provides convenient methods for working with paths.
                        #* Step 3: .resolve() = .resolve() converts the path into an absolute path, resolving relative path components and symbolic links where possible.
                        #* Step 4: .parent = The first .parent gets the directory containing main.py.
                        #* Step 5: .parent.parent = The second .parent moves up one more directory.
                       
                       #! sys.path.insert(0, str(project_dir))
                        #* Step 1: sys.path = The sys module provides information about the Python interpreter.
                        #* Step 2: str(project_dir) = project_dir is a Path object. str() converts it into a regular string.
                        #* Step 3: .insert(0, ...) = The insert() method adds an item at a particular position in a list.
"""

#? module
import math_operation as math_op



print(math_op.add(10, 5))            #* add function called from math_operation module
print(math_op.subtract(10, 5))       #* subtract function called from math_operation module




#? Path vs Path Object
"""
The main difference is:
    Path usually means the location of a file or folder, represented as text or another path representation.
    Path object is a Python object that represents a file or folder path and provides methods to work with it.

            Script:
                from pathlib import Path

                # A path represented as a string
                path1 = "D:/project/script/main.py"

                # A Path object
                path2 = Path("D:/project/script/main.py")

                print(path1)
                print(path2)
                print(type(path1))
                print(type(path2))
                
            Output:
                D:/project/script/main.py
                D:/project/script/main.py
                <class 'str'>
                <class 'pathlib.WindowsPath'>

"""