#..........................................................................

#1) To display 1 to 10 numbers

for i in range(1,11,1):
    print(i)

#..........................................................................


#2) To display even numbers between 1 to 20

for i in range(2,21,2):
    print(i)

for i in range(1,21,1):
    if i%2==0:
     print(i)            
 
#..........................................................................

#3) To display odd numbers between 1 to 20   

for i in range(1,21,2):
    print(i)

for i in range(1,21,1):
    if i%2!=0:
     print(i)

#..........................................................................

#4) To display 10 to 1 numbers

for i in range(10,0,-1):
    print(i)

#..........................................................................

#5) To display square 1 to 10 numbers

for i in range(1,11):
 print(i*i)

print(i,"square=:",i*i)

#..........................................................................

#6) To display cube of 1 to 10 numbers

for i in range(1,11):
    print(i*i*i)
print(i,"cube is:",i*i*i) 

#..........................................................................

#7) To display square of even no and cube of odd numbers between 1 to 20

for i in range(1,21):
    if i%2==0:
        print(i,"square=",i*i)
    else:
        print(i,"cube=",i*i*i)    

#..........................................................................

#8) To calculate sum of 1 to 10 numbers

sum=0
for i in range(1,11):
    sum=sum+i
    print("Sum:",sum)

#..........................................................................

#9) To display factorial of a given no

n=int(input("Enter n= "))
fact=1
for i in range(1,n+1):
    fact=fact*i
print("fact= ",fact)

#..........................................................................

#10) To display square root of 1 to 10

import math
for i in range(1,11):
    print(i,"square root=",math.sqrt(i))

#..........................................................................

#11) To display multiplication table of given no
# 3*1=3
# 3*2=6
# 3*3=9  |
# 3*10=30 

n=3
n=int(input("Enter n= "))
for i in range(1,11):
    print(n ," * ",i ,"=",n*i)

#..........................................................................
