import random
computer=random.choice([0,1,2])
user_input=input("enter your choice-: ")
option_dict={"s":0,"w":1,"g":2}
reverse_dict={0:"snake",1:"water",2:"gun"}
you=option_dict[user_input]
print("user choice",reverse_dict[you])
print("computer choice",reverse_dict[computer])

if(computer== you):
    print("it is draw")
elif((computer-you)== -1 or (computer-you)==2):
    print("you lose")
else:
    print("you win")