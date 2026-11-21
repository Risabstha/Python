
from pathlib import Path
import json

#? since python directly doesn't have a built-in way to store data in json format, instead of appending we save json first and write new json with old data 
folder = Path("expense_tracker")                                        #* this is the parent folder for expenses.json, can represent the folder with Path
FILE_path = folder / "expenses.json"

folder.mkdir(parents=True, exist_ok=True)                               #* create the folder if it doesn't exist, parents=True ==> This means create all missing parent folders too.  , exist_ok=True ==>This means don't raise an error if the folder already exists.

def expense_tracker():
    if not FILE_path.exists():
        FILE_path.write_text("[]", encoding="utf-8")                    #* create the file if it doesn't exist, and write an empty list to store multiple json/ dicts
                                                                        #* We didn't use .touch() because we wanted to create the file with [] inside it, not because we wanted a list file specifically.

    while True:
        #? Read existing expenses, to retain old records and add new ones, we need to read the existing records first
        with FILE_path.open("r", encoding="utf-8") as file:
            expenses = json.load(file)                                  #* You're opening the file as text, then loading its JSON content into a Python object.
            """
            If expenses.json contains:
                [
                    {
                        "date": "2026-10-26",
                        "amount": 500,
                        "category": "Food",
                        "description": "Lunch"
                    }
                ]
            then json.load(file) will convert this into a Python list of dictionaries, which you can then manipulate in your code.
            so expenses will be a list of dictionaries, where each dictionary represents an expense record.
            so when we append at bottom it will append inside the list,
            """

        # Get expense details
        try:
            #? list comprehension to strip whitespace from each item in the input
            date, amount, category, description = [
                item.strip()
                for item in input("Enter date, amount, category, and description separated by commas: ").split(",") 
            ]
            
            amount = float(amount)

            if amount <= 0:
                print("Amount must be greater than zero.")
                return

        except ValueError:
            print("Invalid input. Enter a valid amount and four fields.")
            return

        # Create an expense record
        expense = {
            "date": date,
            "amount": amount,
            "category": category,
            "description": description
        }

        # Add the new record
        expenses.append(expense)

        # Save all records back to JSON
        with FILE_path.open("w", encoding="utf-8") as file:
            json.dump(expenses, file, indent=4)                 #* puts the old + new records back into the file, (indentation) indent=4 makes it more readable

        print("Expense saved successfully!")
        print(expense)

        # Ask if the user wants to add another expense
        if input("Do you want to add another expense? (y/n): ").lower() != "y":
            break
    print("Exiting...")
expense_tracker()

