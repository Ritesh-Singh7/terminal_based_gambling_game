import random
import time
import os
import mysql.connector as sql
from mysql.connector import Error

def get_database():
    try:
        return sql.connect(
                    host="localhost",
                    user="root",
                    password="raj@2005",
                    database="Gamble_DB"
                    )
    except Error as e:
        print(f"DATABASE ERROR: {e}")

def main():
    while True:
        print("\n1. Register\n2. Login\n3. Exit")
        choice = input("Enter choice: ")
        if choice == "1": 
            register()
        elif choice == "2": 
            login()
        elif choice == "3": 
            break
        else: 
            print("Invalid choice.")

def register():
    name=input("Full Name: ")
    email_id=input("Email id: ")
    username=input("Username: ")
    password=input("Password: ")
    confirm_password=input("confirm password: ")
    if email_id.endswith("@gmail.com"):
        mydb=get_database()
        cursor=mydb.cursor()
        query = "SELECT * FROM Users WHERE Username = %s"
        cursor.execute(query, (username,))
        user = cursor.fetchone()
        if user:
            print("Username already exists")
            return main()
        else:
            if password==confirm_password:
                if len(password)>=8:
                    command="INSERT INTO Users (Full_name, Email_id, Username, User_password) VALUES (%s,%s,%s,%s);"
                    cursor.execute(command,(name, email_id, username, password))
                    mydb.commit()
                    print("you have been register")
                    print("please login")
                    return login()
                else:
                    print("password too short")
                    return register()
            else:
                print("Password mismatch")
                print("Register again")
                return register()
    else:
        print("INVALID EMAIL ID (WRITE POPULAR EMAIL ID LIKE GMAIL.COM)")
def login():
    username=input("Username: ")
    password=input("Password: ")
    mydb=get_database()
    cursor=mydb.cursor()
    query = "SELECT * FROM Users WHERE Username=%s AND User_password=%s"
    cursor.execute(query, (username, password))
    user = cursor.fetchone()
    if user:
        print(f"Welcome {user[3]}!") # Assuming name is the first column
        return bank(user[5])
    else:
        print("Invalid username or password.")
        login()

def work(your_money):
    #some work
    bet=input("betting: ")
    #game
    your_money+=bet*2
    return exit()

def bank(your_money):
    print(f'your balance: {your_money}')
# improvement: try and except valueerror gives you no error when enter str or float value inside a int varible like money
    try:
        money=int(input("enter the money you wanna deposit: "))
    except ValueError:
        print("enter a number")
        return bank(your_money)
    if money<10000:
        print("garib")
        print("enter a huge amount")
        time.sleep(3)
        return bank(your_money)
    else:
        os.system('clear')
        print("good luck!!")
        your_money+=money
        return play(your_money)



def play(your_money:int):
    print("which game are you gonna play")
    print("if slot machine enter 'slot'")
    print("if guess the number game enter 'guess'")
    print("if craps(dice game) enter 'cup'")
    print("if wanna exit enter 'exit'")
    what_game=input("").lower()
    if what_game=="slot":
        return slot(your_money)
    elif what_game=="guess":
        return guess_the_number(your_money)
    elif what_game=="cup":
        return cup(your_money)
    elif what_game=="exit":
        return exit(your_money)
    else:
        os.system('clear')
        print("only enter the given name")
        return play(your_money)

def slot(your_money:int):
    os.system('clear')
    symbols=["7","🍒","🍇","🍋","🔔","|","||","|||","🍀"," "]
# Make jackpots rarer and blanks/common symbols more likely.
    weight = [1, 6, 3, 4, 2, 5, 3, 2, 2, 12]  # tune as you like
    try:
        bet=int(input("how much you wanna bet: "))
        spin=int(input("number of time you wanna spin: "))
    except ValueError:
        print("enter a number")
        return slot(your_money)
    if spin*bet<=your_money:
        print("lets play")
        your_money-=(bet*spin)
        for i in range(spin):
            # a=random.choice(symbols)
            # b=random.choice(symbols)
            # c=random.choice(symbols)
# improvement: random.choices provide weight to the symbols so that you dont win too fast
            a, b, c = random.choices(symbols, weights=weight, k=3)
            print(f'[{a}][{b}][{c}]')
            if a==b==c==7:
                print("jackpot!!")
                your_money=bet*200
                break
            elif a==b==c=="🔔":
                print("lottery!")
                your_money=bet*150
                break
            elif a==b==c=="|||":
                print("you won!")
                your_money=bet*100
                time.sleep(3)
            elif a==b==c=="||":
                print("you won!")
                your_money=bet*80
                time.sleep(3)
            elif a==b==c=="|":
                print("you won!")
                your_money=bet*40
                time.sleep(2)
            elif a==b==c=="🍀":
                print("you won!")
                your_money=bet*20
                time.sleep(2)
            elif a==b==c=="🍇":
                print("you won!")
                your_money=bet*12
                time.sleep(1)
            # elif a=="|||" or a=="||"or a=="|" and b=="|||"or b=="||"or b=="|" and c=="|||"or c=="||"or c=="|":
            #     your_money=bet*10
# just made it shorter not much improvement
            elif a in ("|","||","|||") and b in ("|","||","|||") and c in ("|","||","|||"):
                print("you won!")
                your_money=bet*10
                time.sleep(0.5)
            elif a==b==c=="🍋":
                print("you won!")
                your_money=bet*10
                time.sleep(0.5)
            elif a==b==c=="🍒":
                print("you won!")
                your_money=bet*5
                time.sleep(0.25)
            elif a==b=="🍒"or b==c=="🍒"or a==c=="🍒":
                print("you won!")
                your_money=bet*2
                time.sleep(0.25)
            elif a=="🍒" or b=="🍒" or c=="🍒":
                print("you won!")
                your_money+=bet*1.5
                time.sleep(0.1)
            else:
                your_money+=bet*0.5
        print(f'your balance: {your_money}')
        again=str(input("do you wanna play again? (y/n) : ")).lower()
        if again=="y":
            return slot(your_money)
        else:
            os.system('clear')
            return play(your_money)
    else:
        print("paisa bhar garib")
        return bank(your_money)

def guess_the_number(your_money: int):
    os.system('clear')
    try:
        while True:
            if not hasattr(guess_the_number, "has_run"):
                print("Rules: the more you are close to the number the more you win")
                print("bet*10 if guess==number")
                print("bet*5 if guess is 5 less or more than number")
                print("bet*2 if guess is 10 less or more than number")
                print("bet*1.5 if guess is 20 less or more than number")
                print("if you wanna exit game press Ctrl + C ")
                print()
                guess_the_number.has_run = True
            try:
                bet = int(input("how much do you wanna bet: "))
            except ValueError:
                print("enter amount in numbers")
                return cup(your_money)
            
            if bet < 1000:
                print("least you can bet is 1000")
            else:
                if your_money >= bet:
                    your_money -= bet
                    number=random.randrange(0,101)
                    guess=" "
                    while guess not in range(101):
                        try:
                            guess=int(input("guess a number between 0 and 100: "))
                        except ValueError:
                            print("enter a number")

                    if guess==number:
                        print(f'you guessed the number')
                        print(f'the number is {number}\n')
                        print(f'you win {bet*10}')
                        your_money += bet*10
                    elif guess<=number+5 & guess>=number-5:
                        print(f'you were closest to the number')
                        print(f'the number is {number}\n')
                        print(f'you win {bet*5}')
                        your_money += bet*5
                    elif guess<=number+10 & guess>=number-10:
                        print(f'you are very closer to the number')
                        print(f'the number is {number}\n')
                        print(f'you win {bet*2}')
                        your_money += bet*2
                    elif guess<=number+20 & guess>=number-20:
                        print(f'you are close to the number')
                        print(f'the number is {number}\n')
                        print(f'you win {bet*1.5}')
                        your_money += bet*1.5
                    else:
                        print(f'too far from the number')
                        print(f'the number is {number}\n')
                else:
                    os.system('clear')
                    print("paisa bhar garib")
                    return bank(your_money)
    except KeyboardInterrupt:
        os.system('clear')
        return play(your_money)




def cup(your_money:int):
    os.system('clear')
    try:                                 # ye try ke andar ek endless loop run ho raha hai par jab bhi except vala condition match hoga ye run karna band kar dega
        while True:
            if not hasattr(cup, "has_run"):              #iska matlab hai agar nahi hai attribute is casino function mai has run naam ka toh ye karo
                print("if wanna exit from game press Ctrl + C ")
                cup.has_run = True                       #iska matlab hai ab hai attribute casino mai has_run naam ka or uska value true hai
            try:
                bet=int(input("how much do you wanna bet: "))
            except ValueError:
                print("enter amount in numbers")
                return cup(your_money)
            if bet < 1000:
                print("least you can bet is 1000")
            else:
                if your_money >= bet:
                    your_money -= bet
                    print("shuffling cups....")
                    time.sleep(2)
                    print("cup_1  cup_2  cup_3")
                    guess = ''
                    while guess not in [1, 2, 3]:
                        try:
                            guess=int(input("pick a cup by number '1','2','3': "))
                        except ValueError:
                            print("enter a number")

                    cup_with_ball = ['o', 'x', 'x']
                    random.shuffle(cup_with_ball)
                    print(cup_with_ball)
                    if cup_with_ball[guess - 1] != 'o':
                        #here guess-1 as python follows zero based indexing 0,1,2,3
                        print(f"wrong")
                        print(f"try again\n")
                    else:
                        print("🎉 correct guess 🎉")
                        print(f"you won {bet * 2}\n")
                        your_money += (bet * 2)
                else:
                    os.system('clear')
                    print("paisa bhar garib")
                    return bank(your_money)
    except KeyboardInterrupt:                   #keyboardinterrupt means when the user manually interrupts a running program from the keyboard using ctrl + c
        os.system('clear')
        return play(your_money)

def exit(your_money:int):
    os.system('clear')
    print(f'your balance: {your_money}')
    withdraw=input("do you wanna take out your money (y/n): ")
    if withdraw=='y':
        print(f'your balance: {your_money}')
        print(f'Goods and Services Tax (GST): {your_money*0.20}')
        your_money-=(your_money*0.20)
        print(f'Gambling tax : {your_money*0.05}')
        your_money-=(your_money*0.05)
        print(f'total balance you get: {your_money}')
        print('have a great day')
    else:
        mydb=get_database()
        cursor=mydb.cursor()
        command="UPDATE Users SET Your_money=%s"
        print(f'if you wannan play again press')
        print("have a great day")
        

if __name__ == "__main__":
    main()


