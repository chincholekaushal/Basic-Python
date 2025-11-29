#..........................................................................

#1) using the [if else loop]

a=20
if a>=50:
    print("A is a greater then 50")  
else:
    print("A is a smaller than 50")
  
#..........................................................................

#2) to check number is positive and negative 
 
n=45
if n>0:
    print("Number is positive")   
else:
    print("Number is negative")

#..........................................................................

#3) using input fuction

n=int(input("Enter your number = "))
if n>0:
    print("Number is positive")   
else:
    print("Number is negative")

#..........................................................................

#4) to check person eleigible for voting or not

age=int(input("Please enter your current age: "))
if age>=18:
    print("person is eleigible for voting")
else:
    print("Person is not elegible for voting")  
  
#..........................................................................

#5) to find out greater number among 2 numbers

a=int(input("Enter 1st number :"))
b=int(input("Enter 2nd number :"))
if a>b:
    print("A is greater number")
else:
    print("B is a greater number")    

#..........................................................................

#6) to check number is even or odd
#even = 2,4,6,8,10....
#odd  = 1,3,5,7,9....

a=int(input("Enter your number :"))
if a%2==0:
    print("Number is even")
else:
    print("Number is odd")    

#..........................................................................

#7) to check year is leap or not

year=int(input("Enter your year :"))
if (year%4==0 and year%100!=0) or (year%400==0):
    print("This is leap year")
else:
    print("This is  not leap year")  

#..........................................................................


#8) to check character is vowels or not

char=input("Enter a character: ")
if char in ['a','e','i','o','u']:
    print("is a vowel.")
else:
    print("is not a vowel.")

#..........................................................................

#9) to check no is divisible by 3 and 5

num=int(input("Enter a number: "))
if num%3==0 and num%5==0:
    print("Number is divisible by 3 and 5")
else:
    print("Number is not divisible by 3 and 5")

#..........................................................................


#10) calculate profit and loss

cp=int(input("Enter Cost Price: "))
sp=int(input("Enter Selling Price: "))
if sp>cp:
    print("Profit =",sp-cp)
else:
    print("Loss =",cp-sp)


#..........................................................................
