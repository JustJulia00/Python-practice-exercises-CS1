
def binary_calculator_system():
    conversion_goal = input("Would you like to convert binary to decimal or decimal to binary? ")

    if conversion_goal == "decimal to binary":
        decimal_number = int(input("Decimal system number: "))
        output_1 = bin(decimal_number)
        print("your binary number is: " + output_1)

    elif conversion_goal == "binary to decimal":
        binary_number_convertable = input("Binary system number: ")
        output_2 = int(binary_number_convertable, 2)
        print('Decimal:', output_2)
    
    binary_calculator_system()

binary_calculator_system()