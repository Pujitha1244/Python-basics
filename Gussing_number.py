secret_num = 7

guess = input('Guess the secret number between 1-10:')
guess = int(guess)

if guess > 10 or guess<0:
    print("Please select number between 0 to 10")
elif guess == secret_num:
    print('Correct Guess')
elif guess>secret_num:
    print('Secret num is less that gussed number')
elif guess < secret_num:
    print('Secret num is greator that guess number')