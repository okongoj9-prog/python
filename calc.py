def calculator():
    print("Simple calcutor")
    while True:
        operator = input("Enter operator (+,-,*,/) of 'q' to quit: ")

        if operator.lower() == 'q':
            print('fails')
            break

        if operator not in ['+', '-', '*', '/']:
            print('Invalid operator')
            continue

        try:
            num1 = float(input("Enter the value you want: "))
            num2 = float(input("Enter the second value: "))

        except ValueError:
            print("Invalid input")
            continue
        if operator == '+':
            result = num1 + num2
        elif operator == '-':
            result = num1 - num2
        elif operator == '*':
            result = num1 * num2
        elif operator == '/':
            if num2 == 0:
                print('Error')
                continue
        result = num1 / num2

        print(f"Result: {num1} {operator} {num2} = {result}\n")

if __name__ =="__main__":
    calculator()

