#...............................................................................................

#1) ATM project in python that uses loop concepts to perform basic banking operation
#    1) Checking Balance
#    2) Depositing Money
#    3) withdrawing Money
#    4) Exiting


balance=float(input("Enter Your Balance:"))
while True:
    print("\nWelcome to the ATM")
    print("1.Checking Balance ")
    print("2.Depositing Money")
    print("3.Withdrawing Money")
    print("4.exiting")
    choice=int(input("Enter Your Choice(1 to 4):"))
    if choice==1:
        print("You Balance is:",balance)
    elif choice==2:
        deposite=float(input("Enter your deposite amount:"))
        balance=balance+deposite
        print("Amount deposited successfully ...Thank uuuu!!!") 
        print("After Deposite balance is:",balance)   
    elif choice==3:
        withdraw=float(input("Enter Your Withdraw amount:"))  
        if withdraw<=balance:
            balance=balance-withdraw
            print("Amount Withdraw Successfully...Thank u!!")
            print("After Withdraw your Balance is ",balance)
        else:
            print("Your Balance is insefficient ,u cannot withdraw")
    elif choice==4:
        break
    else:
        print("Thank u for Visiting ATM.....")

#.....................................................................................................

 #2) Number guessing game in python using loops and conditional

import random
number=random.randint(1,10)
tries=0
print("Guess the number between 1 and 10!")
while tries<5:
    guess=int(input("Enter your guess: "))
    tries+=1
    if guess==number:
        print("Congratulations! You guessed it right.")
        break
    elif guess<number:
        print("Too low! Try again.")
    else:
        print("Too high! Try again.")
if guess!=number:
    print(f"Sorry! The correct number was {number}.")


#.................................................................................................................



#3) Date valid or not

day=int(input("Enter the day :"))
month=int(input("Enter the month :"))
year=int(input("Enter the year :"))
if (day>1 and day<=31) and (month==1 or month==3 or month==5 or month==7 or month==8 or month==10 or month==12) and (year >= 1000):
    print(day,"-",month,"-",year,"Date is valid")
elif (day>=1 and day<=30)  and (month==4 or month==6 or month==9 or month==11) and (year>=1000):
    print(day,"-",month,"-",year,"Date Is Vaild")
elif (month==2) :
   if (day>=1 and day <=29) and ((year%4 ==0) and year%100!=0 or year%400==0):
     print(day,"-",month,"-",year,"Date is vaild")
   elif  (day>=1 and day<=28) and  (year>=1000):
    print(day,"-",month,"-",year,"date is valid")
   else:
       print(day,"-",month,"-",year,"Date is valid")
else:
    print(day,"-",month,"-",year,"Date is Invalid")
        

#........................................................................................................................
      