#........................................................................

#4) With return type with parameter

#........................................................................

#1) Addition of two number

def add(a,b):
    c=a+b
    return c
resl=add(10,20)
print(resl)

#........................................................................

#2) Area of recatangle

def react(l,b):
    area=l*b
    return area
resl=react(2,4)
print(resl)

#........................................................................

#3) Area of circle

def circle(r):
    area=3.14*r*r
    return area
resl=circle(2)
print(resl)

#.........................................................................

#4) factorial number

def fact(n):
    f=1
    for i in range(1,n+1):
     f=f*i
    return f
resl=fact(4)
print(resl)

#...........................................................................

#5) Grater number among 3 numbers

def greater(a,b,c):
    if a>b and a>c:
       return a
    elif b>a and b>c:
       return b 
    else:
       return c    
resl=greater(10,45,89)  
print(resl)   


#.............................................................................

#6) Armstrong numbers

def armstrong(n): 
    temp=n
    l=len(str(n))   
    total=0
    while n>0:
        r=n%10
        total+=r**l
        n//=10
    return total==temp
num=int(input("Enter your no= "))    
if armstrong(num):
        print("The number is an Armstrong number :")
else:
        print("The number is not an Armstrong number :")   


#..............................................................................

#7) palindrome number

def palindrome(n):
    temp=n
    reverse=0
    while n>0:
       r=n%10
       reverse=reverse*10+r
       n=n//10
    return reverse==temp
num=int(input("Enter your no= "))      
if palindrome(num):
    print("The number is an Palindrome number :")
else:
    print("The number is not an Palindrome number :")


#..............................................................................

#8) To print armstrong no from given list

nums=[407,456,234,153,370,371]

for num in nums:
     num_str=str(num)
     power=len(num_str)
     total=0
     for digit in num_str:
          total+=int(digit)**power
     if num==total:
          print(num) 


#............................................................................

#9) To print  perfect no from a given list

l=[6,12,34,56,28,103]
for num in l:
    sum=0
    for i in range(1,num):
        if num%i==0:
            sum+=i
    if sum==num:
        print(num,"It is a perfect no ")        
    else:
        print(num,"It is not perfect no ")        
    
#..............................................................................