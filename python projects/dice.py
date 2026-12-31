import random

while True:
    
  text=  input("Do you want to play and role the dice(y/n)").lower()
  if (text =='y'):
    random1 = random.randint(1,6)
    random2 = random.randint(1,6)
    print(f"({random1},{random2})")
    
 
  elif(text=='n'):
    print("Thank you have a great day")
    break     

else:
    print("invalid input please rechek it")
