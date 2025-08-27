"""
1. Guess The Number Game:
-we will generate a random number with the help of randint() function from 1 to 100 and ask the user to guess it.
-After every guess, the user will be told if the number is above or below the randomly generated number.
-The user will win if they guess the number maximum five attempts.
-Ask the user to stop or continue playing again.
***
Add another situations like:
level of game (hard (guess 3 times), medium (6 times), easy (10 times)
assume that you have 100$, each game you spent 5$. Play game until you choose stop, report the game you win/lost and amount you have.
"""

if __name__ == '__main__':
    import random
    x=random.randint(1,100)
    time_play=0
    attempts=5
    while time_play<attempts:
        y=int(input("Your number is:"))
        if y==x:
            print("You are the winner!")
            choice=input("Do you want to play again? (y/n)")
            if choice!="y":
                break
        else:
            if y<x:
                print("Too low")
            else:
                print("Too high")
        time_play+=1
    if time_play==attempts:
        print("Good look next time!")

#New upload for guess the number name
if __name__ == '__main__':
    import random
    money=100
    win=0
    lost=0
    print("Guess the Number Game")
    while money>5:
        level=input("Chose a level you want to play (easy/medium/hard): ")
        if level=="easy":
            max_attempts=10
        elif level=="medium":
            max_attempts=6
        else:
            max_attempts=3
        money=money-5
        print("You are spent 5$ for game. Money you have: {money}".format(money=money))
        print("You have {max_attempts} attempt(s)".format(max_attempts=max_attempts))
        k=random.randint(1, 100)
        print("I have choose a number between 1 and 100. Show me your guess number")
        time_play=0
        while time_play < max_attempts:
            y = int(input("Enter your number :"))
            time_play+=1
            if y == k:
                win = win + 1
                money = money + 15
                print("You are the winner!")
                break
            elif y<k:
                print("Too low")
            else:
                print("Too high")
        else:
            lost=lost+1
            print("You lost. The number is {k}.".format(k=k))
        choice = input("Do you want to play again? (y/n):")
        if choice!="y":
            break
    print("Time you win {win} time".format(win=win))
    print("You have lost {lost} time".format(lost=lost))
    print("You have {money} money in your account".format(money=money))


""" 
2.Write a game that simulate rolling a pair of dice.
-If the sum of two faces is greater than 5 à “Tài”
-Otherwise  à “Xỉu”
-User ask for guessing “Tài” or “Xỉu”
-Match the results
-After one turn, ask user for continue playing game.
-**** Extend the game by asking the user to enter an amount of money, then continue playing until the user runs out of money or the user stops playing. Statistics of results.
"""

if __name__ == '__main__':
    import random

    money=int(input("Enter your money :"))
    print("You have {money} money in your account".format(money=money))
    pay=10
    win=0
    lose=0
    result=""
    while money>0:
        if money>pay:
            money=money-pay
            print("You have {money}$ after pay 10$ for game".format(money=money))
        else:
            print("You don not have money in your account")
            break
        choose=input("What do you guess (tai or xiu):")
        x=random.randint(1,6)
        y=random.randint(1, 6)
        total=x+y
        if total>5:
            result="tai"
        else:
            result="xiu"
        if choose==result:
            money=money+5
            win=win + 1
            print("You have win")
        else:
            lose=lose+1
            print("Good luck next time!")
        print("Dice 1 number is {x}".format(x=x))
        print("Dice 2 number is {y}".format(y=y))
        print("Total of two dice is {total}".format(total=total))
        choice=input("Do you want to play again? (y/n):")
        if choice!="y":
            break
    print("Time you win {win} time".format(win=win))
    print("You have lost {lose} time".format(lose=lose))
    print("You have {money} money in your account".format(money=money))


