import random
name = input("Welcome to the rock, paper, scissors game!\nI'm Imii, and we'll be playing together.\nWhat's your name? ")
print(f"Nice to have you here, {name}.")

player = input("What do you choose? Type 'r' for rock, 'p' for paper and 's' for scissors: ").lower()
Computers_choice = ["rock", "paper", "scissors"]
choice = random.choice(Computers_choice)

#STATEMENT VARIABLES
pr = "You chose rock:"
cr = "Imii chose rock:"
pp = "You chose paper:"
cp = "Imii chose paper:"
ps = "You chose scissors:"
cs = "Imii chose scissors:"
draw = "It's a draw!"
pwin = "You win!"
plose = "You lose!"

# ROCK + ROCK
if player == "r" and choice == "rock":
    print(pr)
    print("""
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
""")
    print(cr)
    print("""
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
""")
    print(draw)
    
#ROCK + PAPER
elif player == "r" and choice == "paper":
   print(pr)
   print("""
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
""")
   print(cp)
   print("""
     _______
---'    ____)____
           ______)
          _______)
         _______)
---.__________)
""")
   print(plose)
   
#ROCK + SCISSORS
elif player == "r" and choice == "scissors":
    print(pr)
    print("""
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
""")
    print(cs)
    print("""
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
""")
    print(pwin)
    
#PAPER + ROCK
elif player == "p" and choice == "rock":
    print(pp)
    print("""
     _______
---'    ____)____
           ______)
          _______)
         _______)
---.__________)
""")
    print(cr)
    print("""
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
""")
    print(pwin)
    
#PAPER + PAPER
elif player == "p" and choice == "paper":
    print(pp)
    print("""
     _______
---'    ____)____
           ______)
          _______)
         _______)
---.__________)
""")
    print(cp)
    print("""
     _______
---'    ____)____
           ______)
          _______)
         _______)
---.__________)
""")
    print(draw)
    
#PAPER + SCISSORS
elif player == "p" and choice == "scissors":
    print(pp)
    print("""
     _______
---'    ____)____
           ______)
          _______)
         _______)
---.__________)
""")
    print(cs)
    print("""
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
""")
    print(plose)
    
# SCISSORS + ROCK
elif player == "s" and choice == "rock":
    print(ps)
    print("""
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
""")
    print(cr)
    print("""
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
""")
    print(plose)
    
#SCISSORS + PAPER
elif player == "s" and choice == "paper":
    print(ps)
    print("""
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
""")
    print(cp)
    print("""
     _______
---'    ____)____
           ______)
          _______)
         _______)
---.__________)
""")
    print(pwin)
    
#SCISSORS + SCISSORS
elif player == "s" and choice == "scissors":
    print(ps)
    print("""
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
""")
    print(cs)
    print("""
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
""")
    print(draw)
    
#OTHER INPUT
else:
    print("You have inputed an invalid response. Restart the game and input either 'r' for rock, 'p' for paper or 's' for scissors.")