while True:
    number=input('Enter a number or type quit to exit: ')
    if number.lower()=='quit':
        print('Bye')
        break
    try:
     number=int(number)
    except ValueError:
       print('Enter a valid number!')
       continue
    print(f'\n Multiplication table for {number}:')
    try:
        extent=int(input('How much extent do you need the multiplication table to go:'))
    except ValueError:
       print('Enter a number!')
       continue
    for i in range(1,extent+1):
        product=number*i
        print(f'{number} x {i} = {product}')
    print('-'*40)


    while True:
     again=input('Would you like to try another multiplication table (yes/no)? ')
     if again.lower()=='yes':
        break
     elif again.lower()=='no':
        print('Good Bye')
        exit()
     else:
        print("please type a 'yes' or 'no' only")
