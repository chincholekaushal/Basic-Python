#..............................................................................

#1) ArmStrong Numbers

def armstrong(): 
    n=int(input("Enter your armstrong number: ")) 
    sum=0 
    temp=n
    l=len(str(n))   
    total=0
    while n>0:
        digit=n%10
        total+=digit**l
        n//=10
    if temp==total:
        print("The number is an Armstrong number :")
    else:
        print("The number is not an Armstrong number :")   
 
#armstrong()   

#..............................................................................


#2) Palindrome number

def palindrome():
    n=int(input("Enter your number: "))
    original=n
    reverse=0
    while n>0:
       digit=n%10
       reverse=reverse*10+digit
       n=n//10
    if original==reverse:
      print("The number is an Palindrome number :")
    else:
      print("The number is not an Palindrome number :")

#palindrome()


#..............................................................................


#3) Prime number

def prime():
  num=int(input("Enter a number: "))
  if num>1:
    for i in range(2,num):
        if (num%i)==0:
         print("It is not a prime number.")
         break
    else:
        print("It is a prime number.")
#prime()    


#.................................................................................


#4) Fibonacci series

def fibonacci():
    n=int(input("Enter the fibonacci series:"))
    a,b=0,1
    for i in range(n):
     print(a,end=" ")   
     c=a+b
     a=b
     b=c
#fibonacci()


#..............................................................


while True:
    print(""" Menu Diriven Program
          1.ArmStrong Numbers
          2.Palindrome Number
          3.Prime Number
          4.Fibonacci Series
          5.Exit""")
    ch=int(input("Enter choice= "))
    if ch==1:
        armstrong()
    elif ch==2:
        palindrome()
    elif ch==3:
        prime()
    elif ch==4:
        fibonacci()
    elif ch==5:
        break
    else:
        print("Please enter valid choice")    


#...................................................................
