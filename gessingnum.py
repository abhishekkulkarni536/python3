import random       

print("lets play no. guessing game")
print("pls guess no. between 1 to 20")
max = 5
while True:
    number = random.randint(1,20)
    attempts=0
    won = False
    while attempts < max :
        try:
            guess=int(input("enter number: ").strip())
        except ValueError :
            print('pls enter a whole no. ')
            continue
        attempts += 1
        if guess < number :
            print("too low")
        elif guess > number:
            print("too high")
        else :
            print(f"correct guess in {attempts} attempts ")
            won = True 
            break
        print(f'U have { max - attempts} attempts left ')
    if not won:
        print('game over u attempted all')
    again = input("want to play again (y,yes)").strip().lower()
    if again not in ['y','yes']:
        print('thx for playing !')
        break