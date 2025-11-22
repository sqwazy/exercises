print('Welcome to my simple calculator')
menu=("""
    Choose an operation
    1. Addition(+)
    2. Subtraction(-)
    3. Multiplication(*)
    4. Divison(/)
    5. Modulus(%)
        """)
while True:
    try:
        first_number=int(input('First number: '))
        second_number=int(input('Second number: '))
    except ValueError:
        print("Invalid input please enter a number!")
        continue
    
    print(menu)
    try:
        choice=int(input('Enter choice (1,2,3,4,5) :'))
    except ValueError:
        print('Invalid input please enter a number  from 1 to 5')
        continue

    if choice==1:
        total=first_number+second_number
        print(f'Total of {first_number} and {second_number} is {total}')

    elif choice==2:
        difference=first_number-second_number
        print(f'Difference of {first_number} and {second_number} is {difference}')

    elif choice==3:
        product=first_number*second_number
        print(f'Product of {first_number} and {second_number} is {product}')

    elif choice==4:
        if second_number!=0:
            quotient=first_number/second_number
            print(f'Quotient of {first_number} and {second_number} is {quotient:.2f}')
        else:
            print('The second number cannot be zero')

    elif  choice==5:
        if second_number!=0:
            modulus=first_number%second_number
            print(f'Remainder  is {modulus}')
        else:
            print('The second number cannot be zero')

    else:
        print('Invalid Choice')

    again=input('Do you want to calculate again? (yes/no)')
    if again.lower() =='no':
        print('Goodbye')
        break

    