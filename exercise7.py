while True:
    converter=2.20462
    print('You can quit the program anytime just press/quit')
    description=input("Do you want to convert kg to lbs or lbs to kg: ").lower().replace("-","").replace(" ","")
    if description in ['quit','exit']:
        print('bye')
        break
    if description in ['kgtolbs','ktol','kg','k','kgs','kgstolbs']:
        try:
            weight_kgs=float(input('Enter your weight in kilograms: '))
            converted=weight_kgs*converter
        except ValueError:
            print('Please use numbers only!')
            continue
        print(f'Your weight in pounds is: {converted:.2f} ')
        print('-' * 40) 
    elif description in ['lbstokg','ltok','l','lbstokgs','lbs']:
        try:
            weight_lbs=float(input("Enter your weight in pounds: "))
            converted=weight_lbs/converter
        except ValueError:
             print('Please use numbers only!')
             continue
        print(f'Your weight in kilograms is: {converted:.2f}')
        print('-' * 40) 
    else:
        print("Invalid input")
        print('-' * 40) 