
"""
    A nested package is a package inside another package. It lets you organize a large Python project into smaller groups.
    
    project/
        │
        ├── main.py
        └── math_tools/ — package
                │
                ├── __init__.py
                ├── calculations.py
                └── geometry/ — nested package
                        │
                        ├── __init__.py
                        ├── circles.py
                        └── rectangles.py
                        
    
    from math_tools.geometry.circles import area_of_circle          #* Absolute import from nested package
    from .geometry.circles import area_of_circle                    #* Relative import from nested package
"""


