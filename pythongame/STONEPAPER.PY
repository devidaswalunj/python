from random import *

systemscore=0
userscore=0

for i in range(3):
    x=choice(["stone","paper","scissors"])
    userchoice=input("enter your choice stone/paper/scissors:")
    userchoice=userchoice.lower()
    print("user choice:",userchoice)
    print("system choice:",x)
    if userchoice==x:
        print("draw")
        userscore+=0
        systemscore+=0
    elif userchoice=="stone" and x=="scissors":
        print("user wins")
        userscore+=1
    elif userchoice=="paper" and x=="stone":
        print("user wins")
        userscore+=1
    elif userchoice=="scissors" and x=="paper":
        print("user wins")
        userscore+=1
    else:
        print("system wins")
        systemscore+=1



print("final scores:")
print("user score:",userscore)
print("system score:",systemscore)
if userscore==systemscore:
    print("the game is a draw")
elif userscore>systemscore:
    print("user wins the game")
else:
    print("system wins the game")

 
print("end the game")
