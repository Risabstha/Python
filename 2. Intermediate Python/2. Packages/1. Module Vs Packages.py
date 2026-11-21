"""
    1. Modules vs Packages
    
    Modules: A module is a single Python file (.py) that contains code such as functions, variables, 
             and classes which can be imported and reused in other Python files.
    
    Packages: A package is a way to organize related Python modules into a directory structure. 
              It typically contains multiple modules and an __init__.py file. 
              It allows for a hierarchical structure to organize related modules. 
              
              project/
                │
                ├── main.py
                │
                └── math_tools/                       #* math_tools package ncontains modules for mathematical operations
                        │
                        ├── __init__.py                 #* Traditionally marks a directory as a regular Python package and can contain initialization code.
                        ├── calculations.py             #* Module for mathematical calculations
                        └── geometry.py                 #* Module for geometric calculations
       
                
    How do you import from a package?
        geometry.py         #* module for geometric calculations
            script:
                def area_of_circle(radius):
                    return 3.14159 * radius ** 2
        main.py             #* main script that imports from the package
            script:
                from math_tools.geometry import area_of_circle

                radius = 5
                area = area_of_circle(radius)

                print(f"The area of the circle with radius {radius} is: {area}")
"""


"""
    Circular Imports:
    A circular import happens when Module A imports Module B, and Module B also imports Module A, either directly or through other modules, creating a loop in the
    
        project/
            ├── main.py
            ├── module_a.py
            └── module_b.py
        
        module_a.py
            script:
                from module_b import function_b

                def function_a():
                    print("Function A")
                    
        module_b.py
            script:
                from module_a import function_a

                def function_b():
                    print("Function B")
"""