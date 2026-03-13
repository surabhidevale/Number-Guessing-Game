import random

level=int(input("CHOOSE LEVEL:\n1.Easy Level(1 to 100)\2.Medium Level(1 to 500)\n3.Hard Level(1 to 1000) :"))
print()
if level ==1:
    generated_num=random.randint(1,100)
    print("---> 1.Easy Level (1 to 100)")
elif level==2:
    generated_num=random.randint(1,500)
    print("----> 2.Medium Level (1 to 500)")
elif level==3:
    generated_num=random.randint(1,1000)
    print("----> 3. Hard Level (1 to 1000)")
else:
    print("---> Invalid Choice, Default Level")
    generated_num=random.randint(1,100)
    print("---> 1.Easy Level ( 1 to 100)")
while True:
    guessed_num= int(input("Guess a number:"))
    if guessed_num ==generated_num:
        print("Congratulations,you WON the game!")
        break
    elif guessed_num > generated_num:
        print("Too Large,please try again!")
    elif guessed_num < generated_num:
        print("Too Small,please try again!")
'''

import random
level=int(input("CHOOSE LEVEL : \n1.Easy level(1to100)\n2.Medium Level (1to500)\n3.Hard Level(1 to 1000)"))
print()
if level==1:
     generated_num=random.randint(1,100)
     print("--->Easy Level(1to100)")
elif level==2:
     generated_num=random.randint(1,500)
     print("---> Medium Level (1 to 500)")
elif level==3:
    generated_num=random.randint(1,1000)
    print("--->Hard Level (1 to 1000)")
else :
    print("--->Invalid Lvel,default level")
    generated_num=random.randint (1, 100)
    print("Easy Level (1 to 100)")

while True:
    guessed_num=int(input("Guess Number="))
    if guessed_num==generated_num:
        print("Congratulations,You Won the game!")
        break
    elif guessed_num>generated_num:
        print("Too Large,guess again")
    elif guessed_num<generated_num:
        print("Too Small, guess again")

attempt=3 #0
password="surabhi"
while attempt>0:#0>0-->False
    
    user_password = input("Enter Password=")
    if user_password == password:
        print("Login Successfully")
        break
    else:
        print("Wrong Password,Enter again")
        attempt-=1
        if attempt == 0:
            print("you lost 3 attempts")'''
            
        










































    







































