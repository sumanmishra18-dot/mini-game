# rock,paper and scissor
import random
choices=("r","p","s")
user_choice=input("rock,paper,or scissors?(r/p/s): ").lower()
if user_choice not in choices:
    print("invalid choice")
computer_choice=random.choice(choices)  
print(f"you chose {user_choice}")  
print(f"computer chose {computer_choice}")
if user_choice==computer_choice:
    print("tie")
elif (user_choice=="r"and computer_choice=="s") or ( user_choice=="p" and computer_choice=="r") or (user_choice=="s"and computer_choice=="p"):
    print("🎉🎉 conguartulation you win the game🎉🎉")  
else:
    print("😔you lose the game😔")        
