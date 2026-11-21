
import json
from collections import Counter

#? Counter() is a special tool in Python that makes counting how many times something appears easy. It comes from Python's built-in collections module.
level_counts = Counter()                    #* creating the Counter, initially empty, to count the log levels (error, info, warning) in the log file

#? this works for log files that has each log entry as a JSON object on a new line, which is the case for the combined.log file

with open("logs/combined.log", "r", encoding="utf-8") as file:
    for line in file:                                                   #* rads the file one line (each line is one complete JSON log entry.) at a time, which is memory efficient for large files
        log = json.loads(line)                                          #* loads each line(json) as a JSON object 

        #? When you read JSON using json.loads(), Python converts the JSON object into a dictionary. Then you can use .get() to retrieve its values.
        level = log.get("level", "unknown").lower()                     #* gets the log level from each line (error, info, warning), If the key "level" doesn't exist, it returns "unknown" instead of raising a KeyError.
        level_counts[level] += 1                                        #* counter will have 3 entries, (error, info, warning) and their respective counts 

print("Log level summary:")

for level, count in level_counts.items():
    print(f"{level}: {count}")
