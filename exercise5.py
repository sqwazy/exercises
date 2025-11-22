first_number=int(input('Give me first number:'))
second_number=int(input('Give me second number:'))
total=first_number+second_number
print(f'Total of {first_number} and {second_number} is {total}')
product=first_number*second_number
print(f'Product of {first_number} and {second_number} is {product}')
if second_number!=0:
    quotient=first_number/second_number
    print(f'Quotient of {first_number} and {second_number} is {quotient:.2f}')
else:
    print('The second number cannot be zero')
difference=first_number-second_number
print(f'Difference of {first_number} and {second_number} is {difference}')
if second_number!=0:
    modulus=first_number%second_number
    print(f'Reminder  is {modulus}')
else:
    print('The second number cannot be zero')