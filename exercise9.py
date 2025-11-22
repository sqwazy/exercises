import random
while True:
    secret=random.randint(1,20)
    print('Guess a number between 1 and 20 or enter quit to exit: ')
    attempts=0
    while True:
        guess=input('Your guess: ')
        if guess.lower()=="quit":
            print(f'Bye the secret number was {secret}')
            exit()
        try:
            guess=int(guess)
        except ValueError:
            print('Enter a number from 1 to 20 please')
            continue
        if guess<1 or guess>20:
            print('Enter a number from 1 to 20 please!')
            continue
        attempts+=1
        if guess>secret:
            print("Too high try again")
        elif guess<secret:
            print('Too low try again')
        else:
            print(f'Congratulations correct guess,you got it after {attempts} tries')
            break
    again=input("Would you like to play the game again (yes/no)")
    if again.lower()=='no':
        print('Thanks for playing')
        break

