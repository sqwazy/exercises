converter=2.20462
while True:
    menu=("""
Choose:
1.Kg to Lbs
2.Lbs to Kg
3.Quit
""")
    print(menu)
    try:
        choice=int(input("Choose option 1,2 or 3: "))
    except ValueError:
         print("choose 1,2 or 3 ")
         continue
    if choice==1:
        try:
            weight_kgs=float(input('Enter your weight in kilograms: '))
            converted=weight_kgs*converter
        except ValueError:
            print('Please use numbers only!')
            continue
        print(f'Your weight in pounds is: {converted:.2f}lbs ')
        print('-' * 40) 

    elif choice==2:
        try:
            weight_lbs=float(input("Enter your weight in pounds: "))
            converted=weight_lbs/converter
        except ValueError:
             print('Please use numbers only!')
             continue
        print(f'Your weight in kilograms is: {converted:.2f}kgs')
        print('-' * 40) 

    elif choice==3:
         print('Bye')
         break
    else:
      print("Invalid choice please choose 1,2 or 3")