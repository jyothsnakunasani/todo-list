import random

def guess(x):
    yourguess = random.randint(1,x)
    guess = 0
    while guess != yourguess:
        guess =int(input(f'guess another number between 1 and {x}:'))
        if guess< yourguess:
            print('its too low')
        elif guess> yourguess:
            print('its too high')

    print('you got it')



