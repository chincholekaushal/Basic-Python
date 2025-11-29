#..........................................................................

#Fibonacci series

n=int(input("Enter the fibonacci series:"))
a,b=0,1
for i in range(n):
    print(a,end=" ")   
    c=a+b
    a=b
    b=c

#output :-
#Enter the fibonacci series:5
# 0 1 1 2 3

#..........................................................................

#Reverse Number

n=int(input("Enter your no:"))
while n>0:
    r=n%10
    print(r,end=" ")
    n=n//10

#output :-
# Enter your no: 5 6
#   6 5

#..........................................................................

#Sum of digit

n=int(input("Enter your no:"))
sum=0
while n>0:
    r=n%10
    sum=sum+r
    n=n//10
print(sum)  

# output :-
# Enter your no: 1 2 3
#  6

#.........................................................................

#ArmStrong Numbers

n=int(input("Enter your armstrong number: "))
sum=0
temp=n
l=len(str(n))
while n>0:
    a=n%10
    sum=sum+a**l
    n=n//10
if(sum==temp):
    print("The number is an Armstrong number :")
else:
    print("The number is not an Armstrong number :")   


# output:-
#  Enter your armstrong number: 153
#  The number is an Armstrong number 

#..........................................................................

#Palindrome number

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


#output:-
# Enter your number: 121
# The number is an Palindrome number

#..........................................................................

#prime number

num=int(input("Enter a number: "))
if num>1:
    for i in range(2,num):
        if (num%i) == 0:
            print("It is not a prime number.")
            break
    else:
        print("It is a prime number.")


#output :-
#Enter your number : 2
#It is a prime number

#..........................................................................

#perfect number

num=int(input("Enter a number: "))
sum=0
for i in range(1,num):
    if num%i==0:
        sum+=i
if sum==num:
    print("It is a perfect number.")
else:
    print("It is not a perfect number.")


#output :-
#Enter your number : 28
#It is a perfect number

#..........................................................................
