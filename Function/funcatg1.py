#....................................................................

#Categories of function

#...................................................................

#1) without return type without parameter

#....................................................................

#1) Factorial number

def fact():
   n=int(input("Enter no= "))
   f=1
   for i in range(1,n+1):
    f=f*i
   print("Factorial= ",f) 

fact()

#.......................................................................

#2) Grater number among 3 numbers

def greater():
    a=int(input("Enter 1st no= "))
    b=int(input("Enter 2nd no= "))
    c=int(input("Enter 3rd no= "))
    if a>b and a>c:
       print("1st no is a greater ")
    elif b>a and b>c:
       print("2nd no is a greater ")   
    else:
       print("3rd no is a greater ")
    
greater() 

#..........................................................................