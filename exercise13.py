while True:
    even_count=0
    odd_count=0
    count=input('How many numbers do you want to enter or type quit to exit? ')

    if count.lower()=='quit':
        print('Bye')
        break
    if  not count.isdigit():
        print('Enter a valid number')
        continue
    
    count=int(count)

    for i in range(count):
      while True:
            
        number=input(f"Enter number {i + 1}: ")
        if number.lstrip('-').isdigit():
            number=int(number)
            break
        print('Enter digits only!')
          
      if number%2==0:
          even_count+=1
      else:
          odd_count+=1

    print(f'The number of even numbers: {even_count}')
    print(f'The number of odd numbers: {odd_count}')
    print('-' * 40)
    while True:
     again=input('Would you like to repeat the program yes/no? ')
     if again in ('yes','no'):
        break
     print('please enter yes or no only')
    if again=='no':
       print('Goodbye')
       break
                
        