
"""
    Exception:
        An exception is an error or unusual condition that occurs while a Python program is running and interrupts its normal execution.
    
    Common types of exceptions
        Exception	                When it happens
        ------------------------------------------------------------------
        ZeroDivisionError	        Dividing by zero
        TypeError	                Using incompatible types
        ValueError	                Correct type, but invalid value
        NameError	                Using a name that doesn't exist
        IndexError	                Accessing a list index that doesn't exist
        KeyError	                Accessing a missing dictionary key
        FileNotFoundError	        Trying to open a file that doesn't exist
        ImportError	                A requested import cannot be completed
        InsufficientBalanceError	Attempting to withdraw more money than available
        
    Handling exceptions:
        try:
            # Code that may raise an exception
        except ExceptionType:
            # Code to handle the exception
        except ZeroDivisionError:                                                   #* handling multiple exceptions
            # Code to handle division by zero
        else:
            # Code that runs if no exception occurs
        finally:
            # Code that runs regardless of whether an exception occurred or not
            
            
    Raising exceptions:
        def check_age(age):
            if age < 0:
                raise ValueError("Age cannot be negative.")

            print("Age is valid.")
        
    
    Create custom exceptions: using classes
    
        class InsufficientBalanceError(Exception):
            pass
        
        def withdraw(balance, amount):
            if amount > balance:
                raise InsufficientBalanceError("Not enough money.")

            return balance - amount
"""


def divide(a, b):
    try:
        result = a / b
    except ZeroDivisionError:
        print("Error: Division by zero is not allowed.")
    except TypeError:
        print("Error: Invalid types for division. Please provide numbers.")
    else:
        print(f"The result of {a} divided by {b} is: {result}")
    finally:
        print("Execution completed.")
        
        
divide(10, 2)  # Valid division

print("-----------------------------")

divide(10, 0)  # Division by zero

print("-----------------------------")



def check_age(age):
    if age < 0:
        raise validAgeError("Age cannot be negative.")
    elif age > 120:
        raise validAgeError("Age cannot be greater than 120.")
    print("Age is valid.")

check_age(25)  # Valid age

print("-----------------------------")