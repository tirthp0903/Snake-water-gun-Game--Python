import random

def game_win(user, computer):
    if user == computer:
        return None
    
    #snake vs water:
    if user == "s" and computer == "w":
        return True
    if user == "w" and computer == "s":
        return False
    
    #gun vs snake:
    if user == "g" and computer == "s":
            return True
    if user == "s" and computer == "g":
            return False

    #water vs gun:
    if user == "w" and computer == "g":
        return True
    if user == "g" and computer == "w":
        return False
    
    


print("Computer's turn : Snake(s), Water(w) and Gun(g)")
rand_no = random.randint(1,3)

if rand_no == 1:
    computer = "s"
elif rand_no == 2:
    computer = "w"
else:
    computer = "g"
    
    
user = input("User's turn : Snake(s), Water(w) and Gun(g) : ").lower()


result = game_win(user, computer) #Returns True if you win, False if you lose, None for draw

print(f"You Chose : {user}")
print(f"Computer chose : {computer}")

if result is None:
    print("Its a draw !!")
elif result:
    print("You Won !!")
else:
    print("You lose !!")

