print('\n\n Menu')
print('1, to sum integers from 1 to N')
print('2, to evaluate simple 2 number expressions (e.g. 2+3)')
print('3, to end program')
choice = 0

while choice != 3:
    choice = int(input('Enter from 1 to 3: '))

    if choice == 1:
        N = int(input('Enter N: '))
        result = (N * (N+1)) / 2
        print(result)

    elif choice == 2:
        num1, operation, num2 = input('Enter an expression equation: ')
        num1, num2 = float(num1), float(num2)


        if operation == '+':
            print(num1 + num2)

        elif operation == '-':
            print(num1 - num2)

        elif operation == '*':
            print(num1 * num2)

        elif operation == '%':
            print(num1 % num2)

        elif operation == '/':
            try:
                division = num1 / num2
                print(division)
            except ZeroDivisionError:
                print('division by zero')


        elif operation == '**':
            print(num1 ** num2)

        else:
            print('Invalid input')

    else:
        print('PROGRAM ENDED!!')
        break







