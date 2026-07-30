'''this is my First Project NAme = Rock Paper and Scissor 
I create this code in August 2025 for O Level '''

import random

choices = ["rock", "paper", "scissors"]

player_score = 0
computer_score = 0

print("Rock Paper Scissors Game")
print("Type 'quit' to stop anytime\n")

while True:
    player = input("Choose: rock, paper, or scissors? ").lower()
    if player == "quit" or player == "q":
        break
    if player not in choices:
        print("Wrong word! Please type: rock, paper, or scissors")
        continue
    computer = random.choice(choices)
    print(f"\nYou chose   : {player}")
    print(f"Computer chose: {computer}\n")
    if player == computer:
        print("Tie!")
    elif (player == "rock" and computer == "scissors") or \
         (player == "paper" and computer == "rock") or \
         (player == "scissors" and computer == "paper"):
        print("You WIN!")
        player_score += 1
    else:
        print("Computer WINS!")
        computer_score += 1
    print(f"Score → You: {player_score} | Computer: {computer_score}")
    print("-" * 40)
print("\nGame Over!")
print(f"Final Score → You: {player_score} | Computer: {computer_score}")
if player_score > computer_score:
    print("You are the CHAMPION!")
elif player_score < computer_score:
    print("Computer wins the match!")
else:
    print("It's a Tie Match!")
print("Thanks for playing!")
