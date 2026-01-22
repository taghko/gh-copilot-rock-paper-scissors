# Write a rock, paper, scissors game
import random
def get_user_choice():
    choice = input("Enter rock, paper, or scissors: ").lower()
    while choice not in ['rock', 'paper', 'scissors']:
        choice = input("Invalid choice. Please enter rock, paper, or scissors: ").lower()
    return choice
def get_computer_choice():
    return random.choice(['rock', 'paper', 'scissors'])
def determine_winner(user_choice, computer_choice):
    if user_choice == computer_choice:
        return "It's a tie!"
    elif ((user_choice == 'rock' and computer_choice == 'scissors') or
          (user_choice == 'paper' and computer_choice == 'rock') or
          (user_choice == 'scissors' and computer_choice == 'paper')):
        return "You win!"
    else:
        return "Computer wins!" 
def play_game():
    user_choice = get_user_choice()
    computer_choice = get_computer_choice()
    print(f"You chose: {user_choice}")
    print(f"Computer chose: {computer_choice}")
    result = determine_winner(user_choice, computer_choice)
    print(result)
if __name__ == "__main__":
    play_game()
# Add Lizard and Spock options
import random
def get_user_choice():
    choice = input("Enter rock, paper, scissors, lizard, or spock: ").lower()
    while choice not in ['rock', 'paper', 'scissors', 'lizard', 'spock']:
        choice = input("Invalid choice. Please enter rock, paper, scissors, lizard, or spock: ").lower()
    return choice
def get_computer_choice():
    return random.choice(['rock', 'paper', 'scissors', 'lizard', 'spock'])
def determine_winner(user_choice, computer_choice):
    if user_choice == computer_choice:
        return "It's a tie!"
    elif ((user_choice == 'rock' and computer_choice in ['scissors', 'lizard']) or
          (user_choice == 'paper' and computer_choice in ['rock', 'spock']) or
          (user_choice == 'scissors' and computer_choice in ['paper', 'lizard']) or
          (user_choice == 'lizard' and computer_choice in ['spock', 'paper']) or
          (user_choice == 'spock' and computer_choice in ['scissors', 'rock'])):
        return "You win!"
    else:
        return "Computer wins!"
def play_game():
    user_choice = get_user_choice()
    computer_choice = get_computer_choice()
    print(f"You chose: {user_choice}")
    print(f"Computer chose: {computer_choice}")
    result = determine_winner(user_choice, computer_choice)
    print(result)
if __name__ == "__main__":
    play_game()
    


