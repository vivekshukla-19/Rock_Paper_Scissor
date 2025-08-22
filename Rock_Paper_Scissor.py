import random

game = ["rock","paper","scissor"]
computer = random.choice(game)

user = input("Enter your choice (rock, paper, or scissor) : ").lower()

print("\n")
if(user == "rock" or user == "paper" or user == "scissor"):             # if user in game:
    print(f"you choose : {user}\ncomputer choose : {computer}")
    

    if ( computer == user ):
        print("It's Draw ")
    elif(user == "rock" and computer == "scissor" or
       user == "paper" and computer == "rock" or
       user == "scissor" and computer == "paper"):
        print("You Win ") 
    else:
        print("Computer Win ")

else:
    print("try again !!")


print("Thanks for playing ")


