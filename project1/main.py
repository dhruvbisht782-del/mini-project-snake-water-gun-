import random
computer=random.choice([0,1,2])
user_input=input("enter your choice-: ")
option_dict={"s":0,"w":1,"g":2}
reverse_dict={0:"snake",1:"water",2:"gun"}

if user_input not in option_dict:
    print("your choice is invalid")
else:
    you=option_dict[user_input]
    print("user choice",reverse_dict[you])
    print("computer choice",reverse_dict[computer])

    if(computer== you):
        print("Match draw")
    elif(computer==0 and you==1):
         print("you lose")
    elif(computer==0 and you==2):
        print("winner! winner! chicken dinner...")
    elif(computer==1 and you==0):
        print("you win!")
    elif(computer==1 and you==2):
        print("you lose")
    elif(computer==2 and you==0):
        print("you lose")
    elif(computer==2 and you==1):
        print("you win")
    else:
       print("kuch to gadbad hai!!") 