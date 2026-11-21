
math_operations = ["add", "subtract", "multiply", "divide", "modulus", "clear"]


def first_number():
    value1 = int(input("Enter first number: "))
    return value1

def calculator():
    print("\n================ CLI Calculator================")

    print("Select operation:")
    for index, value in enumerate(math_operations):
            print(f"{index + 1}. {value}")
            
    value1 = first_number()
    
    prev_result = value1        #* putting it outside loop to prevent reset of prev_result to value1 every time the loop runs

        
    while True:                 # when program runs it will always be true

        choice = int(input("Enter Operation (1-6): "))
        
        if choice != 6:
            value2 = int(input("Enter another number: "))            # 2 values at a time        
        
        if choice == 1:
            prev_result = prev_result + value2
            print("------------------")
            print(f"| Addition: {prev_result} |")
            print("------------------")

        elif choice == 2:
            prev_result = prev_result - value2
            print("---------------------")
            print(f"| Subtraction: {prev_result} |")
            print("---------------------")
        elif choice == 3:
            prev_result = prev_result * value2
            print("--------------------------")
            print(f"| Multiplication: {prev_result} |")
            print("--------------------------")
        elif choice == 4:
            if value2 == 0:
                print("Error: Division by zero is not allowed.")
            else:
                prev_result = prev_result / value2
                print("--------------------")
                print(f"| Division: {prev_result} |")
                print("-------------------")
        elif choice == 5:
            prev_result = prev_result % value2
            print("----------------------")
            print(f"| Modulus: {prev_result} |")
            print("----------------------")
        elif choice == 6: 
            print("---------------------")
            print("| Result cleared. |")
            print("----------------------")
            value1 = first_number()     
            prev_result = value1                        #* resetting prev_result to new value1                              
        else:
            print("Invalid input. Please try again.")
            
calculator()




"""
    This CLI calculator allows users to perform basic arithmetic operations such as addition, subtraction, multiplication, division, and modulus. The user can input two numbers and select an operation to perform on them. The result of the operation is displayed, and the user can continue performing operations on the result or clear the result to start with a new number. The program handles division by zero by displaying an error message.
    
    patter :
        enter number -> choose oeration -> enter another number -> see result
        
        if needed to perform another operation, the user can continue with the result or clear it to start fresh.
        (result is stored in prev_result variable) -> select operation -> enter another number -> see result
        
"""