import random
print ('Welcome to indian Railway')

def menu1():
    global q
    q = input("Enter the train no or  name: ")
    print("**********Seat Availability Status of", q , "***********")
    print("Train name is:" , q)
    for i in range(1,30):
       print("S1/" , i)
    
    


    
    

def menu2():
    global name , age , mn , tkt
    s= input("Enter the journey start station: ")
    e = input("Enter the journey end station: ")
    print(s ,"to" , e)
    name = str(input("enter your name:"))
    age = int(input("enter your age:"))
    mn = int(input("Mobile no.:"))
    print("      ********** ")
    print("Your ticket is succesfully booked")
    print("your Journey details are below")
    print("Train name is:" , q)
    print(s ,"to",  q)
    
    print("Name:", name)
    print("age:", age)
    tkt = random.randint(1,30)
    print("Ticket no.: S1/", tkt)

def menu3():
   c= input("Are you sure want to cancel the ticket? Y/N:")

   if c.lower() == 'y':
    print("your ticket has been succesfully canceled")
   elif c.lower()=="n":
    print("your ticket is not cancel")
    print("Your Current Status is")    
    tkt = random.randint(1,30)
    print("Ticket no.: S1/", tkt)
   else:
    print("Enter the correct input")

def menu4():
    print("Name:", name)
    print("age:", age)
    print("Ticket no.: S1/", tkt)
def menu5():
    av = [1, 2, 3, 4, 5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21, 22,23,24,25,26,27,28,29]
    av.remove(tkt)
    print("     Available Seats:")
    for av in av:
        print("S1/", av)
    

def menu6():
   print("Thank you for choosing Indian Railway")
   exit()
   

    
    

def main():
    while True:
      print("    ")
      print("*****Our Services******")
      print("1. Seat Availability")
      print("2. Ticket Booking")
      print("3. Ticket Cancel")
      print("4. view Ticket")
      print("5. Afrer Booking view Available seats")
      print("6. Exit")
      s = int(input("choose any menu: "))

      if s == 1:
         menu1()    
      elif s == 2:
         menu2()
      elif s== 3:
         menu3()
      elif s== 4:
         menu4()         
      elif s== 5:
         menu5()
      elif s==6:
         menu6()    
      else:
        print("Enter the correct no.")

main()

