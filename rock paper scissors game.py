#Rock paper scissors game

import random
item_list=["rock","paper","scissors"]
   
user_choice=input("enter your move: ")
comp_choice=random.choice(item_list)

print(f"User choice={user_choice}, computer choice={comp_choice}")

if user_choice==comp_choice:
    print("Both chooses same: = Match Tie")

elif user_choice=="Rock":
      if comp_choice=="Paper":
          print("Paper covers rock")
        else:
           print("Rock smashes scissor = You Win")

elif user_choice=="Paper":
     if comp_choice=="Scissors":
          print("scissor cut paper,Computer win")
    else:
       print("Paper cover rock,You win")

elif user_choice=="Scissor":
     if comp_choice=="Paper":
         print("Scissor cut paper,You Win")
    else:
       print("Rock smashes scissor,Computer Win")
               