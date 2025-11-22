while True:
    number=input("Enter any number or enter quit to exit:")
    if number.lower=='quit':
        print('Goodbye')
        break
    try:
     number=int(number)
    except ValueError:
        print('Please enter a number!')
        continue
    if number>0 and number%2==0:
        print('The number is positive even')

    elif number>0 and number%2!=0:
        print('The number is positive and odd ')

    elif number<0 and number%2==0:
        print("Number is negative even")

    elif number<0 and number%2!=0:
        print("Number is negative odd")
        
    else:
        print('Number is equal to zero')
       
        
