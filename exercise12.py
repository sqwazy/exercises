print('Tempertaure Converter')
print('Choose the converison you want from the menu below')
menu=("""
    Choose:
    1.Celcius to fahrenheit
    2.Fahrenheit to Celsius
    3.Celcius to Kelvin
    4.Kelvin to Celcius
    5.Quit the program
    """
)
while True:
    print(menu)
    try:
        choice=int(input("Enter option 1,2,3,4 or 5: "))
    except ValueError:
        print('Enter a number 1,2,3,4 or 5')
        continue
    if choice==1:
        try:
            c=float(input('Enter celcius units: '))
        except ValueError:
            print("Enter celcius units in number format only!")
            continue
        f=(c*1.8)+32
        print(f'The output after conversion is: {f:.2f}Fahrenheits')
        print('-'*40)
    
    elif choice==2:
        try:
            f=float(input('Enter fahrenheit units:  '))
        except ValueError:
            print("Enter fahrenheit units in number formats only!")
            continue
        c=(f-32)/1.8
        print(f'The ouput after converison is: {c:.2f} degrees celcius')
        print('-'*40)

    elif choice==3:
        try:
            c=float(input('Enter Celcius units: '))
        except ValueError:
            print("Enter Celcius units in number formats only!")
            continue
        k=c+273
        print(f'The ouput after converison is: {k:.2f}kelvins')
        print('-'*40)

    elif choice==4:
        try:
            k=float(input('Enter Kelvin units: '))
        except ValueError:
             print("Enter Kelvin units in number formats only!")
             continue
        c=k-273
        print(f'The ouput after converison is: {c:.2f} degrees celcius')
        print('-'*40)

    elif choice==5:
        print('Bye')
        break
        
    else:
        print("Invalid Choice!")
    again=input("Would you like to make another conversion (yes/no)? ")
    if again.lower()=='no':
        print('Bye')
        break