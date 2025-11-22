import math
while True:
    number=input("Enter any number or enter quit to exit:")
    if number.lower()=='quit':
        print('Goodbye')
        break
    try:
     number=int(number)
    except ValueError:
        print('Please enter a number!')
        continue

    if number>0 and number%2!=0:
        print('The number is positive odd ')

    elif number>0 and number%2==0:
        print('The number is positive even')

    elif number<0 and number%2==0:
        print("Number is negative even")

    elif number<0 and number%2!=0:
        print("Number is negative odd")
        
    else:
        print('Number is equal to zero')

    if number > 1:
        is_prime = True
        limit=int(math.sqrt(number))+1
        for i in range(2, limit):
         if number % i == 0:
          is_prime = False
          break
        if is_prime:
         print('It is a prime number')
        else:
         print('It is not a prime number')
    else:
        print('Prime check not applicable for numbers less than 2')
    print('-' * 40)