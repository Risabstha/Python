
"""
 2. Built-in Python modules
        - math
            Mathematical operations, square roots, trigonometry, factorials.
            math.sqrt(64)
        - random
            Random numbers, selecting items, shuffling lists.
            random.randint(1, 10)
        - datetime
            Dates, times, formatting, date differences.
            datetime.now()
        - os and pathlib
            Working with folders, file paths, and the operating system. Prefer pathlib for many modern file-path tasks.
            Path("data").exists()
        - json
            Reading and writing JSON data, commonly used in APIs.
            json.loads('{"name": "Ram"}')
        - time
            Pauses, timestamps, and elapsed-time measurements.
            time.sleep(2)
        - sys
            Python interpreter information, command-line arguments, and import paths.
            sys.argv
        - logging
            Recording application events, warnings, and errors.
            logging.info("Task completed")
            
"""

import os
from pathlib import Path
import json
import sys
import math
import time
import logging
import random