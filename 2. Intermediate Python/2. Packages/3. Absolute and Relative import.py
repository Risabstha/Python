

"""
    Absolute and Relative import
        
    project/
        ├── main.py
        └── math_tools/                     #* package
            ├── __init__.py
            ├── calculations.py
            └── geometry/                   #* nested package
                ├── __init__.py
                └── circles.py

    #? Absolute import
    An absolute import uses the full path from the top-level package to the module you want to import.
        =>  from math_tools.geometry.circles import area_of_circle

    #? Relative import  ( this works if the main.py or script file is inside math_tools package )
    A relative import specifies a module's location relative to the current module's package, using dots (.).
        =>  from .geometry.circles import area_of_circle
"""